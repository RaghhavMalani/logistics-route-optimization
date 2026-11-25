"""Execute only the user-approved CSV subset after verified full local backup."""
import base64
import argparse
import csv
from datetime import datetime, timezone
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
import time
import uuid

from critical_export_local import CLI, railway, digest

WORKSPACE = Path('D:/LogisticOptimization-_Capstone_168')
BACKUP = WORKSPACE / 'backups/2026-11-23-full'
EVIDENCE = WORKSPACE / 'work/disk-cleanup-20261124'
SCRIPTS = Path(__file__).resolve().parent


def main():
    global EVIDENCE
    parser = argparse.ArgumentParser()
    parser.add_argument('--evidence', type=Path, default=EVIDENCE)
    parser.add_argument('--previous-receipt', type=Path)
    parser.add_argument('--retire-only', action='store_true')
    args = parser.parse_args()
    EVIDENCE = args.evidence.resolve()
    assert EVIDENCE.is_relative_to(WORKSPACE / 'work/disk-cleanup-20261124')
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((BACKUP / 'manifest.json').read_text(encoding='utf-8'))
    verification = json.loads((BACKUP / 'VERIFIED.json').read_text())
    assert manifest['localVerification']['allMemberHashesVerified']
    assert verification['manifestSha256'] == digest(BACKUP / 'manifest.json')
    assert verification['archiveSha256'] == digest(BACKUP / 'volume.tar.gz')
    records = {r['path']: r for r in manifest['completion']['records'] if r['kind'] == 'file'}
    csv_path = SCRIPTS.parent / 'docs/data-retention/PROPOSED_ACTIONS.csv'
    rows = list(csv.DictReader(csv_path.open(encoding='utf-8-sig')))
    candidates, old = [], []
    prefix = '/app/state/'
    old_prefix = '.release-backups/20261112-133446-cargo-1154c2ea/'
    for row in rows:
        if row['group'] not in ('retire-old-full', 'raw-envelope-3d', 'raw-original-3d', 'duplicate-report-3d'):
            continue
        assert row['path'].startswith(prefix)
        relative = row['path'][len(prefix):]
        assert relative in records, 'Approved file absent from verified full copy'
        copied = records[relative]
        assert int(row['bytes']) == copied['bytes'], 'Candidate changed since proposal; keep it for separate review'
        if row['expected_sha256']:
            assert copied['sha256'] == row['expected_sha256']
        if row['group'] == 'retire-old-full':
            assert relative.startswith(old_prefix)
            old.append({'path': relative[len(old_prefix):], 'bytes': copied['bytes'], 'sha256': copied['sha256']})
        else:
            candidates.append({'path': relative, 'bytes': copied['bytes'], 'sha256': copied['sha256'], 'group': row['group']})
    assert len(old) == 5568
    payload = {'operationId': '20261124-approved-disk-' + uuid.uuid4().hex[:8],
               'oldSignature': 'd9c0d133731827dcdbc85f0066e171b9701d94de77b354d2684938722c0e2449',
               'keepSignature': 'c5d3cca9db8e6e72beade0e9b14723269d84ac5ddc0b4296659ddef258076977',
               'approvedOldListDigest': hashlib.sha256(json.dumps(sorted(old, key=lambda r: r['path']), sort_keys=True).encode()).hexdigest(),
               'fullArchiveSha256': verification['archiveSha256'], 'backupLocallyVerified': True,
               'candidates': candidates, 'approvedCsvSha256': digest(csv_path)}
    if args.retire_only:
        payload['phase'] = 'retire-only'
        payload['candidates'] = []
    if args.previous_receipt:
        previous_path = args.previous_receipt.resolve()
        assert previous_path.is_relative_to(WORKSPACE / 'work/disk-cleanup-20261124')
        previous = json.loads(previous_path.read_text())
        assert previous['noSqlMutations'] and previous['noCheckpoint'] and previous['noVacuum'] and previous['noRepack']
        payload.update({'oldRetiredReceiptPath': (previous['aggregatePath'].rsplit('/', 1)[0] + '/receipt.json').removeprefix('/app/state/'),
                        'oldRetiredReceiptSha256': hashlib.sha256(json.dumps(previous, indent=2).encode()).hexdigest()})
    keyname = 'portwatch-approved-cleanup-' + uuid.uuid4().hex
    key = EVIDENCE / keyname
    remote_folder = '/tmp/' + keyname
    attempted = False
    lookup = 'query {sshPublicKeys(first:100){edges{node{id name}}}}'

    def remote(command):
        argv = [*CLI, 'ssh', '--project', '983b8896-688f-47ea-a693-6985e84ab03b',
                '--environment', '7a940de4-9c13-411e-ad59-eb30ee42a9d4',
                '--service', '128a61e8-a333-4c93-aa77-550d4e923495', '--identity-file', str(key), '--', command]
        result = subprocess.run(argv, capture_output=True, text=True, encoding='utf-8', timeout=600)
        if result.returncode:
            (EVIDENCE / 'cleanup-remote-errors.log').write_text(result.stderr, encoding='utf-8')
            raise RuntimeError('Remote cleanup operation failed; inspect private error receipt')
        return result.stdout

    def python(code):
        encoded = base64.b64encode(code.encode()).decode()
        return remote("python -B -c 'import base64;exec(base64.b64decode(\"" + encoded + "\"))'")

    def transfer(name, data):
        encoded = base64.b64encode(gzip.compress(data, compresslevel=1)).decode()
        python("from pathlib import Path; p=Path(" + repr(remote_folder + '/' + name) + ");p.touch(exist_ok=False)")
        for start in range(0, len(encoded), 18000):
            block = encoded[start:start + 18000]
            python("from pathlib import Path;p=Path(" + repr(remote_folder + '/' + name) + ");p.open('a').write(" + repr(block) + ")")

    def invoke(mode, current_payload):
        name = 'payload-' + uuid.uuid4().hex + '.b64'
        transfer(name, json.dumps(current_payload).encode())
        code = "import base64,gzip,json;from pathlib import Path;p=Path(" + repr(remote_folder) + ");ns={'__name__':'portwatch_operator'};exec(gzip.decompress(base64.b64decode((p/'operator.b64').read_text())),ns);payload=json.loads(gzip.decompress(base64.b64decode((p/" + repr(name) + ").read_text())));ns['guarded_cleanup'](payload," + repr(mode) + ")"
        output = python(code)
        lines = [line[8:] for line in output.splitlines() if line.startswith('PWCLEAN:')]
        assert len(lines) == 1
        return json.loads(lines[0])

    try:
        subprocess.run(['ssh-keygen', '-t', 'ed25519', '-N', '', '-C', keyname, '-f', str(key), '-q'],
                       check=True, capture_output=True)
        attempted = True
        railway('mutation($input:SshPublicKeyCreateInput!){sshPublicKeyCreate(input:$input){id name}}',
                {'input': {'name': keyname, 'publicKey': Path(str(key) + '.pub').read_text().strip()}})
        python("from pathlib import Path;p=Path(" + repr(remote_folder) + ");assert p.parent==Path('/tmp') and p.name.startswith('portwatch-approved-cleanup-');p.mkdir(mode=0o700)")
        source = (SCRIPTS / 'full_volume_remote.py').read_bytes() + b'\n' + (SCRIPTS / 'approved_disk_cleanup.py').read_bytes()
        transfer('operator.b64', source)
        print('Read-only verification of full sets, current references and canonical reports', flush=True)
        plan = invoke('plan', payload)
        (EVIDENCE / 'cleanup-plan.json').write_text(json.dumps(plan, indent=2), encoding='utf-8')
        identity = sorted([{key: r[key] for key in ('path', 'bytes', 'sha256', 'group')}
                           for r in plan['retireFiles'] + plan['candidates']], key=lambda r: r['path'])
        for row in identity:
            assert records[row['path']]['sha256'] == row['sha256']
        history = {'recordedAt': datetime.now(timezone.utc).isoformat(), 'fullArchiveSha256': verification['archiveSha256'],
                   'fullManifestSha256': verification['manifestSha256'], 'approvedCsvSha256': digest(csv_path),
                   'filesBeforeDeletion': identity, 'keptFullSet': '.release-backups/20261114-170743-ui-3aa28590'}
        (EVIDENCE / 'ROLLBACK_HISTORY.json').write_text(json.dumps(history, indent=2), encoding='utf-8')
        (EVIDENCE / 'ROLLBACK.md').write_text('# Approved disk cleanup rollback history\n\n'
            'Production remains 3aa2859, deployment 18d755a3-c18b-4d94-8d03-878eaaf6f197.\n\n'
            'The full local archive and manifest are at ' + str(BACKUP) + '.\n'
            'Every selected file path, byte size and pre-deletion SHA-256 is in ROLLBACK_HISTORY.json.\n'
            'To recover a deleted non-database file, select exactly state/<relative path> from volume.tar.gz, '
            'verify its recorded SHA-256, then restore that exact path via authenticated SSH. Do not extract the whole archive over the running service. '
            'The retired full-set directory can be restored independently; live SQLite restore requires a separate all-writers maintenance window.\n', encoding='utf-8')
        # Verify the locally persisted history before authorizing remote mutation.
        assert json.loads((EVIDENCE / 'ROLLBACK_HISTORY.json').read_text()) == history
        payload.update({'historyRecorded': True,
                        'historySelectionDigest': hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()})
        counts = {}
        for row in identity:
            counts[row['group']] = counts.get(row['group'], 0) + 1
        print('Recorded exact deletion history:', json.dumps(counts), '; applying only this selection', flush=True)
        result = invoke('apply', payload)
        (EVIDENCE / 'cleanup-receipt.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
        counts = {}
        for row in result['deleted']:
            counts[row['group']] = counts.get(row['group'], 0) + 1
        print(json.dumps({'deleted': counts, 'beforeFreeBytes': result['beforeFreeBytes'],
                          'afterFreeBytes': result['afterFreeBytes'], 'skipped': len(result['skipped']),
                          'noRepack': True, 'noCheckpoint': True, 'noVacuum': True}), flush=True)
    finally:
        if attempted:
            try:
                python("from pathlib import Path;import shutil;p=Path(" + repr(remote_folder) + ").resolve();assert p.parent==Path('/tmp') and p.name==" + repr(keyname) + ";shutil.rmtree(p) if p.exists() else None")
            except Exception:
                pass
        removed = not attempted
        for retry in range(5) if attempted else []:
            try:
                for item in railway(lookup)['sshPublicKeys']['edges']:
                    if item['node']['name'] == keyname:
                        railway('mutation($id:String!){sshPublicKeyDelete(id:$id)}', {'id': item['node']['id']})
                removed = not any(item['node']['name'] == keyname for item in railway(lookup)['sshPublicKeys']['edges'])
                if removed:
                    break
            except (RuntimeError, OSError, ValueError):
                pass
            time.sleep(2)
        (EVIDENCE / 'cleanup-key-removed.json').write_text(json.dumps({'name': keyname, 'removed': removed}))
        for file in (key, Path(str(key) + '.pub')):
            assert file.parent == EVIDENCE
            if file.exists():
                file.unlink()
        assert removed, 'Temporary SSH key absence not verified'


if __name__ == '__main__':
    main()
