"""Stream critical SQLite snapshots; never open source SQLite or write its volume.

All SQLite recovery/backup operations run on stable byte copies under /tmp.
The wire protocol is consumed privately by critical_export_local.py, not logged.
"""
import base64
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import tempfile
import time
import zlib


NONCRITICAL = {
    'source-snapshots.sqlite3', 'live/source-snapshots.sqlite3', 'live/freshness.sqlite3',
    'live/data/cache/preview_public_seed/weather/public_weather_forecasts.sqlite3',
    'live/data/cache/preview_public_seed/feedback/public_feedback.sqlite3',
    'live/data/cache/preview_public_seed/public_port_pilot/public_ports.db',
}


def fingerprint(path):
    try:
        stat = path.stat()
        return stat.st_ino, stat.st_size, stat.st_mtime_ns
    except FileNotFoundError:
        return None


def critical_paths(root):
    result = []
    for folder, dirs, files in os.walk(root, followlinks=False):
        parent = Path(folder)
        dirs[:] = [name for name in dirs if not (parent/name).is_symlink()
                   and not (parent == root and name == '.release-backups')]
        for name in files:
            path = parent/name
            if path.is_symlink() or not path.is_file():
                continue
            if path.relative_to(root).as_posix() in NONCRITICAL:
                continue
            with path.open('rb') as stream:
                if stream.read(16) == b'SQLite format 3\x00':
                    result.append(path)
    return sorted(result)


def snapshot(source, work):
    """Return a WAL-inclusive normalized copy after a source-stability check."""
    copied, target = work/'source.sqlite3', work/'export.sqlite3'
    wal = Path(str(source)+'-wal')
    for attempt in range(5):
        before = [fingerprint(source), fingerprint(wal)]
        shutil.copyfile(source, copied)
        copied_wal = Path(str(copied)+'-wal')
        if before[1] is not None:
            shutil.copyfile(wal, copied_wal)
        elif copied_wal.exists():
            copied_wal.unlink()  # Only the freshly created /tmp working copy.
        after = [fingerprint(source), fingerprint(wal)]
        if before == after:
            break
        time.sleep(.25)
    else:
        raise RuntimeError('Source did not reach a stable copy window')
    origin = sqlite3.connect(copied)
    destination = sqlite3.connect(target)
    try:
        origin.backup(destination, pages=256, sleep=.01)
        destination.execute('PRAGMA journal_mode=DELETE')
        if destination.execute('PRAGMA integrity_check').fetchall() != [('ok',)]:
            raise RuntimeError('Snapshot integrity failed')
        tables = {}
        for (name,) in destination.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchall():
            quote = '"'+name.replace('"','""')+'"'
            tables[name] = destination.execute('SELECT COUNT(*) FROM '+quote).fetchone()[0]
        destination.commit()
    finally:
        destination.close()
        origin.close()
    with target.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    return target, {'bytes':target.stat().st_size, 'sha256':digest, 'tables':tables,
                    'snapshotAt':datetime.now(timezone.utc).isoformat(),
                    'sourceFilesStableDuringCopy':True, 'walIncluded':before[1] is not None,
                    'integrityCheck':'ok'}


def emit(payload):
    print('PWDB:'+json.dumps(payload,separators=(',',':')),flush=True)


def main():
    assert os.environ.get('RAILWAY_PROJECT_ID') == '983b8896-688f-47ea-a693-6985e84ab03b'
    assert os.environ.get('RAILWAY_ENVIRONMENT_ID') == '7a940de4-9c13-411e-ad59-eb30ee42a9d4'
    assert os.environ.get('RAILWAY_SERVICE_ID') == '128a61e8-a333-4c93-aa77-550d4e923495'
    assert os.environ.get('PORTWATCH_RELEASE_SHA') == '3aa285903d795d785b562d44502b6f72d5bf6f8d'
    root, scratch = Path('/app/state').resolve(), Path('/tmp').resolve()
    assert root.is_mount() and os.stat(root).st_dev != os.stat(scratch).st_dev
    paths = critical_paths(root)
    required = 2*max(path.stat().st_size for path in paths)+128*1024*1024
    assert shutil.disk_usage(scratch).free >= required, 'Insufficient ephemeral scratch space'
    os.nice(10)
    emit({'type':'begin','count':len(paths),'sourceSha':os.environ['PORTWATCH_RELEASE_SHA'],
          'sourceDeployment':os.environ.get('RAILWAY_DEPLOYMENT_ID'),
          'startedAt':datetime.now(timezone.utc).isoformat(), 'productionVolumeWrites':False})
    for index, source in enumerate(paths):
        work = Path(tempfile.mkdtemp(prefix='portwatch-export-',dir=scratch)).resolve()
        try:
            target, metadata = snapshot(source, work)
            emit({'type':'file','index':index,'path':source.relative_to(root).as_posix(),**metadata})
            compressor = zlib.compressobj(level=1,wbits=31)
            compressed_hash = hashlib.sha256()
            compressed_size = 0
            with target.open('rb') as stream:
                while chunk := stream.read(1024*1024):
                    block = compressor.compress(chunk)
                    if block:
                        compressed_hash.update(block);compressed_size += len(block)
                        emit({'type':'chunk','data':base64.b64encode(block).decode()})
            block = compressor.flush()
            compressed_hash.update(block);compressed_size += len(block)
            emit({'type':'chunk','data':base64.b64encode(block).decode()})
            emit({'type':'endfile','gzipBytes':compressed_size,'gzipSha256':compressed_hash.hexdigest()})
        finally:
            if work.parent != scratch or not work.name.startswith('portwatch-export-'):
                raise RuntimeError('Unsafe scratch cleanup target')
            shutil.rmtree(work)  # Strictly /tmp, never /app/state.
    if paths != critical_paths(root):
        raise RuntimeError('Critical database path set changed during export')
    emit({'type':'complete','count':len(paths),'finishedAt':datetime.now(timezone.utc).isoformat(),
          'sourceVolumeFilesDeleted':0,'sourceVolumeFilesWritten':0,
          'consistency':'Each DB is transactionally consistent; this is not a cross-database global transaction.'})


if __name__ == '__main__':
    main()
