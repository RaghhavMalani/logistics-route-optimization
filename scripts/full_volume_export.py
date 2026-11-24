"""Receive a private full-volume archive, verify all hashes and copied SQLite."""
import argparse
import base64
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import sqlite3
import subprocess
import tarfile
import tempfile
import time
import uuid

from critical_export_local import CLI, railway, digest


def verify(destination, manifest):
    expected = {row['path']: row for row in manifest['completion']['records']}
    assert len(expected) == len(manifest['completion']['records'])
    seen, databases, byte_count = set(), 0, 0
    active_group = None
    scratch_parent = destination / 'verification-scratch'
    scratch_parent.mkdir(exist_ok=True)

    def check_database():
        nonlocal databases
        if active_group:
            db = sqlite3.connect(str(scratch_parent / 'database.sqlite3'))
            try:
                assert db.execute('PRAGMA integrity_check').fetchall() == [('ok',)], active_group
            finally:
                db.close()
            databases += 1
        for file in scratch_parent.iterdir():
            assert file.parent == scratch_parent and file.is_file()
            file.unlink()

    with tarfile.open(destination / 'volume.tar.gz', 'r|gz') as archive:
        for member in archive:
            parts = PurePosixPath(member.name).parts
            assert parts[0] == 'state' and len(parts) > 1 and '..' not in parts
            relative = '/'.join(parts[1:])
            assert relative in expected and relative not in seen, relative
            row = expected[relative]
            group = row.get('sqliteGroup')
            if group != active_group:
                check_database()
                active_group = group
            if member.isfile():
                assert row['kind'] == 'file' and member.size == row['bytes']
                stream = archive.extractfile(member)
                checksum = hashlib.sha256()
                count = 0
                output = None
                if group and not relative.endswith('-shm'):
                    suffix = relative[len(group):]
                    assert suffix in ('', '-wal', '-journal')
                    output = (scratch_parent / ('database.sqlite3' + suffix)).open('xb')
                try:
                    while chunk := stream.read(1024 * 1024):
                        checksum.update(chunk)
                        count += len(chunk)
                        if output:
                            output.write(chunk)
                finally:
                    if output:
                        output.close()
                assert count == row['bytes'] and checksum.hexdigest() == row['sha256'], relative
                byte_count += count
            elif member.isdir():
                assert row['kind'] == 'directory'
            elif member.issym():
                assert row['kind'] == 'symlink' and member.linkname == row['target']
            else:
                raise ValueError('Unexpected archive entry type')
            seen.add(relative)
    check_database()
    scratch_parent.rmdir()
    assert seen == set(expected)
    return {'allMemberHashesVerified': True, 'paths': len(seen), 'logicalBytes': byte_count,
            'sqliteIntegrityChecks': databases, 'verifiedAt': datetime.now(timezone.utc).isoformat()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--destination', type=Path, required=True)
    parser.add_argument('--evidence', type=Path, required=True)
    args = parser.parse_args()
    destination, evidence = args.destination.resolve(), args.evidence.resolve()
    workspace = Path('D:/LogisticOptimization-_Capstone_168').resolve()
    assert destination.is_relative_to(workspace / 'backups')
    assert evidence.is_relative_to(workspace / 'work')
    assert not destination.exists(), 'Never overwrite a full backup'
    destination.mkdir(parents=True)
    evidence.mkdir(parents=True, exist_ok=True)
    if CLI[0].lower().endswith('node.exe'):
        identity = subprocess.check_output(['whoami', '/user', '/fo', 'csv', '/nh'], text=True)
        sid = identity.strip().split(',')[-1].strip('"')
        subprocess.run(['icacls', str(destination), '/inheritance:r', '/grant:r',
                        '*' + sid + ':(OI)(CI)F', '*S-1-5-18:(OI)(CI)F'], check=True, capture_output=True)
    keyname = 'portwatch-full-export-' + uuid.uuid4().hex
    key = evidence / keyname
    attempted, process = False, None
    begin, completion = None, None
    lookup = 'query {sshPublicKeys(first:100){edges{node{id name}}}}'
    try:
        subprocess.run(['ssh-keygen', '-t', 'ed25519', '-N', '', '-C', keyname, '-f', str(key), '-q'],
                       check=True, capture_output=True)
        attempted = True
        railway('mutation($input:SshPublicKeyCreateInput!){sshPublicKeyCreate(input:$input){id name}}',
                {'input': {'name': keyname, 'publicKey': Path(str(key) + '.pub').read_text().strip()}})
        source = Path(__file__).with_name('full_volume_remote.py').read_bytes()
        encoded = base64.b64encode(source).decode()
        command = "python -B -c 'import base64;exec(base64.b64decode(\"" + encoded + "\"))'"
        argv = [*CLI, 'ssh', '--project', '983b8896-688f-47ea-a693-6985e84ab03b',
                '--environment', '7a940de4-9c13-411e-ad59-eb30ee42a9d4',
                '--service', '128a61e8-a333-4c93-aa77-550d4e923495', '--identity-file', str(key), '--', command]
        with (evidence / 'full-export-errors.log').open('wb') as errors, (destination / 'volume.tar.gz').open('xb') as output:
            process = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=errors)
            for line in process.stdout:
                if not line.startswith(b'PWFULL:'):
                    continue
                row = json.loads(line[7:])
                if row['type'] == 'begin':
                    begin = row
                    print('Full export started:', row['initialPaths'], 'paths;', row['freeBefore'], 'free source bytes', flush=True)
                elif row['type'] == 'chunk':
                    output.write(base64.b64decode(row['data'], validate=True))
                elif row['type'] == 'progress':
                    print('Captured', row['paths'], 'paths', flush=True)
                elif row['type'] == 'complete':
                    completion = row
            if process.wait() != 0:
                raise RuntimeError('Full export failed; no production cleanup permitted')
        assert begin and completion and not completion['finalExistingPathsUncaptured']
        assert (destination / 'volume.tar.gz').stat().st_size == completion['archiveBytes']
        assert digest(destination / 'volume.tar.gz') == completion['archiveSha256']
        manifest = {'version': 'portwatch-full-volume-v1', 'source': begin, 'completion': completion}
        (destination / 'manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
        print('Transport checksum verified; checking every archive member and SQLite copy', flush=True)
        receipt = verify(destination, manifest)
        manifest['localVerification'] = receipt
        (destination / 'manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
        checks = ''.join(row['sha256'] + '  state/' + row['path'] + '\n'
                         for row in completion['records'] if row['kind'] == 'file')
        (destination / 'FILE_SHA256SUMS.txt').write_text(checks, encoding='utf-8')
        (destination / 'SHA256SUMS.txt').write_text(''.join(digest(destination / name) + '  ' + name + '\n'
                     for name in ('volume.tar.gz', 'manifest.json', 'FILE_SHA256SUMS.txt')), encoding='utf-8')
        receipt.update({'archiveBytes': completion['archiveBytes'], 'archiveSha256': completion['archiveSha256'],
                        'manifestSha256': digest(destination / 'manifest.json'), 'destination': str(destination)})
        (destination / 'VERIFIED.json').write_text(json.dumps(receipt, indent=2), encoding='utf-8')
        (evidence / 'full-export-verified.json').write_text(json.dumps(receipt, indent=2), encoding='utf-8')
        print(json.dumps(receipt), flush=True)
    finally:
        if process and process.poll() is None:
            process.terminate()
            process.wait(timeout=20)
        removed = not attempted
        if attempted:
            for retry in range(5):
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
        (evidence / 'full-export-key-removed.json').write_text(json.dumps({'name': keyname, 'removed': removed}))
        for file in (key, Path(str(key) + '.pub')):
            assert file.parent == evidence
            if file.exists():
                file.unlink()
        assert removed, 'Temporary SSH key absence not verified'


if __name__ == '__main__':
    main()
