"""Read-only production verification; SQLite runs only on ephemeral copies."""
import base64
import gzip
import json
from pathlib import Path
import subprocess
import time
import uuid

from critical_export_local import CLI, railway

EVIDENCE = Path('D:/LogisticOptimization-_Capstone_168/work/disk-cleanup-20261124')
SCRIPTS = Path(__file__).resolve().parent
AUDIT = r'''
for key, expected in {
 'RAILWAY_PROJECT_ID':'983b8896-688f-47ea-a693-6985e84ab03b',
 'RAILWAY_ENVIRONMENT_ID':'7a940de4-9c13-411e-ad59-eb30ee42a9d4',
 'RAILWAY_SERVICE_ID':'128a61e8-a333-4c93-aa77-550d4e923495',
 'PORTWATCH_RELEASE_SHA':'3aa285903d795d785b562d44502b6f72d5bf6f8d',
}.items(): assert os.environ.get(key)==expected
assert ROOT.is_mount() and ROOT.stat().st_dev != SCRATCH.stat().st_dev
assert shutil.disk_usage(SCRATCH).free > 2*1024**3
os.nice(10)
kept=verify_set(KEEP_SET,'c5d3cca9db8e6e72beade0e9b14723269d84ac5ddc0b4296659ddef258076977')
databases=[]; files=[]; results=[]
for folder,dirs,names in os.walk(ROOT,followlinks=False):
 parent=Path(folder)
 for name in names:
  path=parent/name
  if path.is_symlink() or not path.is_file():continue
  rel=path.relative_to(ROOT).as_posix();files.append(rel)
  if rel.startswith('.release-backups/'):continue
  with path.open('rb') as reader:
   if reader.read(16)==bytes.fromhex('53514c69746520666f726d6174203300'):databases.append(path)
assert len(databases)>=177, 'Database discovery missed runtime stores present in the verified full copy'
for path in sorted(databases):
 work=Path(tempfile.mkdtemp(prefix='portwatch-final-check-',dir=SCRATCH)).resolve()
 try:
  copied,versions=copied_database(path,work)
  db=sqlite3.connect(copied)
  try:
   check=db.execute('PRAGMA integrity_check').fetchall()
   assert check==[('ok',)], 'Copied database failed integrity check'
   results.append({'path':path.relative_to(ROOT).as_posix(),'integrityCheck':'ok','walIncluded':versions[str(path.relative_to(ROOT))+'-wal'] is not None})
  finally:db.close()
 finally:
  assert work.parent==SCRATCH and work.name.startswith('portwatch-final-check-')
  shutil.rmtree(work)
assert not (ROOT/OLD_SET).exists()
print('PWVERIFY:'+json.dumps({'sourceSha':os.environ['PORTWATCH_RELEASE_SHA'],
 'deployment':os.environ.get('RAILWAY_DEPLOYMENT_ID'),'runtimeDatabases':results,
 'keptFullSet':KEEP_SET,'keptFullSetFilesVerified':len(kept),'oldFullSetAbsent':True,
 'remainingFiles':files,'freeBytes':shutil.disk_usage(ROOT).free,
 'sourceVolumeFilesWritten':0,'sourceVolumeFilesDeleted':0,
 'verifiedAt':datetime.now(timezone.utc).isoformat()},separators=(',',':')))
'''


def main():
    keyname = 'portwatch-final-disk-check-' + uuid.uuid4().hex
    key = EVIDENCE / keyname
    attempted = False
    lookup = 'query {sshPublicKeys(first:100){edges{node{id name}}}}'
    try:
        subprocess.run(['ssh-keygen', '-t', 'ed25519', '-N', '', '-C', keyname, '-f', str(key), '-q'],
                       capture_output=True, check=True)
        attempted = True
        railway('mutation($input:SshPublicKeyCreateInput!){sshPublicKeyCreate(input:$input){id name}}',
                {'input': {'name': keyname, 'publicKey': Path(str(key) + '.pub').read_text().strip()}})
        source = (SCRIPTS / 'full_volume_remote.py').read_bytes() + b'\n' + (SCRIPTS / 'approved_disk_cleanup.py').read_bytes() + b'\n' + AUDIT.encode()
        encoded = base64.b64encode(gzip.compress(source)).decode()
        command = "python -B -c 'import base64,gzip;exec(gzip.decompress(base64.b64decode(\"" + encoded + "\")),{\"__name__\":\"disk_verification\"})'"
        argv = [*CLI, 'ssh', '--project', '983b8896-688f-47ea-a693-6985e84ab03b',
                '--environment', '7a940de4-9c13-411e-ad59-eb30ee42a9d4', '--service',
                '128a61e8-a333-4c93-aa77-550d4e923495', '--identity-file', str(key), '--', command]
        result = subprocess.run(argv, capture_output=True, text=True, encoding='utf-8', timeout=600)
        (EVIDENCE / 'final-database-check-errors.log').write_text(result.stderr, encoding='utf-8')
        assert result.returncode == 0, 'Read-only database verification failed'
        lines = [line[9:] for line in result.stdout.splitlines() if line.startswith('PWVERIFY:')]
        assert len(lines) == 1
        receipt = json.loads(lines[0])
        assert len(receipt['runtimeDatabases']) >= 177, 'Incomplete runtime database verification'
        deleted = []
        for phase in ('retire', 'runtime-final'):
            deleted += json.loads((EVIDENCE / phase / 'cleanup-receipt.json').read_text())['deleted']
        assert not {r['path'] for r in deleted} & set(receipt['remainingFiles'])
        receipt['allApprovedDeletedPathsConfirmedAbsent'] = True
        (EVIDENCE / 'final-database-check.json').write_text(json.dumps(receipt, indent=2), encoding='utf-8')
        print(json.dumps({'runtimeDatabasesIntegrityOk': len(receipt['runtimeDatabases']),
                          'retainedBackupFilesVerified': receipt['keptFullSetFilesVerified'],
                          'allDeletedPathsAbsent': True, 'sourceWrites': 0,
                          'freeBytes': receipt['freeBytes'], 'sha': receipt['sourceSha']}), flush=True)
    finally:
        removed = not attempted
        for attempt in range(5) if attempted else []:
            try:
                for item in railway(lookup)['sshPublicKeys']['edges']:
                    if item['node']['name'] == keyname:
                        railway('mutation($id:String!){sshPublicKeyDelete(id:$id)}', {'id': item['node']['id']})
                removed = not any(r['node']['name'] == keyname for r in railway(lookup)['sshPublicKeys']['edges'])
                if removed:
                    break
            except (RuntimeError, OSError, ValueError):
                pass
            time.sleep(2)
        (EVIDENCE / 'final-database-check-key-removed.json').write_text(json.dumps({'name': keyname, 'removed': removed}))
        for path in (key, Path(str(key) + '.pub')):
            assert path.parent == EVIDENCE
            if path.exists():
                path.unlink()
        assert removed, 'Temporary key absence not verified'


if __name__ == '__main__':
    main()
