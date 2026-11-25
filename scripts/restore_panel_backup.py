"""Restore a private local rehearsal copy; never contacts Railway or providers."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import sqlite3
import subprocess
import tarfile


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--destination', type=Path, required=True)
    args = parser.parse_args()
    target = args.destination.resolve()
    assert target == Path('G:/PortWatchPanelFallback/20261126-3aa2859').resolve()
    assert not target.exists(), 'Never overwrite an existing fallback'
    backup = Path('D:/LogisticOptimization-_Capstone_168/backups/2026-11-23-full')
    archive = backup / 'volume.tar.gz'
    assert hashlib.file_digest(archive.open('rb'), 'sha256').hexdigest() == 'e05eca5a313c31734468ab3c738aafdd7e25cd6be8d6806c75f792a6df46fdc6'
    manifest = json.loads((backup / 'manifest.json').read_text(encoding='utf-8'))
    expected = {r['path']: r for r in manifest['completion']['records']}
    required = sum(r.get('bytes', 0) for r in expected.values() if not r['path'].startswith('.release-backups/'))
    total, _, free = shutil.disk_usage(target.anchor)
    assert free >= required * 1.5 and (free - required) / total >= .2
    target.mkdir(parents=True)
    identity = subprocess.check_output(['whoami', '/user', '/fo', 'csv', '/nh'], text=True)
    sid = identity.strip().split(',')[-1].strip('"')
    subprocess.run(['icacls', str(target), '/inheritance:r', '/grant:r', '*' + sid + ':(OI)(CI)F',
                    '*S-1-5-18:(OI)(CI)F'], check=True, capture_output=True)
    state = target / 'state'
    state.mkdir()
    verified, databases, skipped = [], set(), []
    with tarfile.open(archive, 'r|gz') as stream:
        for member in stream:
            parts = PurePosixPath(member.name).parts
            assert parts[0] == 'state' and '..' not in parts
            relative = '/'.join(parts[1:])
            if not relative or relative.startswith('.release-backups/') or relative == '.release-backups':
                continue
            if relative.endswith('-shm'):
                skipped.append(relative)  # Rebuilt only in this newly created local copy.
                continue
            output = (state / relative).resolve()
            assert output.is_relative_to(state)
            if member.isdir():
                output.mkdir(parents=True, exist_ok=True)
            else:
                assert member.isfile(), 'Do not follow archive links'
                row = expected[relative]
                output.parent.mkdir(parents=True, exist_ok=True)
                digest = hashlib.sha256()
                source = stream.extractfile(member)
                with output.open('xb') as writer:
                    while block := source.read(1024 * 1024):
                        digest.update(block)
                        writer.write(block)
                assert output.stat().st_size == row['bytes'] and digest.hexdigest() == row['sha256']
                verified.append(relative)
                if row.get('sqliteGroup') == relative:
                    databases.add(relative)
    assert len(databases) == 177
    for relative in sorted(databases):
        db = sqlite3.connect(state / relative)
        try:
            assert db.execute('PRAGMA integrity_check').fetchall() == [('ok',)], relative
        finally:
            db.close()
    receipt = {'sourceArchiveSha256': 'e05eca5a313c31734468ab3c738aafdd7e25cd6be8d6806c75f792a6df46fdc6',
               'restoredRuntimeFiles': len(verified), 'databaseIntegrityChecks': len(databases),
               'omittedFrozenBackupSets': True, 'regeneratedLocalSharedMemoryFiles': len(skipped),
               'bytesVerifiedBeforeLocalSqliteRecovery': required, 'state': str(state),
               'networkCalls': 0, 'productionChanges': 0}
    (target / 'RESTORE_RECEIPT.json').write_text(json.dumps(receipt, indent=2), encoding='utf-8')
    print(json.dumps(receipt), flush=True)


if __name__ == '__main__':
    main()
