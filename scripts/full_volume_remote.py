"""Private full-volume stream. Never writes to /app/state or opens source SQLite."""
import base64
from datetime import datetime, timezone
import gzip
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import tarfile
import tempfile
import time

ROOT = Path('/app/state')
SCRATCH = Path('/tmp')


def fingerprint(path):
    try:
        item = path.lstat()
        return (item.st_ino, item.st_size, item.st_mtime_ns, item.st_mode)
    except FileNotFoundError:
        return None


def emit(row):
    print('PWFULL:' + json.dumps(row, separators=(',', ':')), flush=True)


class Frames:
    def __init__(self):
        self.hash = hashlib.sha256()
        self.size = 0

    def write(self, block):
        self.hash.update(block)
        self.size += len(block)
        if block:
            emit({'type': 'chunk', 'data': base64.b64encode(block).decode()})
        return len(block)

    def flush(self):
        pass


def tree():
    result = {}
    for folder, dirs, files in os.walk(ROOT, followlinks=False):
        parent = Path(folder)
        for name in list(dirs):
            path = parent / name
            if path.is_symlink():
                dirs.remove(name)
            result[path.relative_to(ROOT).as_posix()] = path.lstat()
        for name in files:
            path = parent / name
            try:
                result[path.relative_to(ROOT).as_posix()] = path.lstat()
            except FileNotFoundError:
                pass
    return result


def copy_stable(paths, work):
    for attempt in range(12):
        before = {p: fingerprint(ROOT / p) for p in paths}
        copied = {}
        try:
            for index, relative in enumerate(paths):
                if before[relative] is not None:
                    target = work / str(index)
                    shutil.copyfile(ROOT / relative, target)
                    copied[relative] = target
            if before == {p: fingerprint(ROOT / p) for p in paths}:
                return copied, before
        except FileNotFoundError:
            pass
        time.sleep(.2)
    raise RuntimeError('No stable source-copy interval; export is incomplete')


def main():
    for key, expected in {
        'RAILWAY_PROJECT_ID': '983b8896-688f-47ea-a693-6985e84ab03b',
        'RAILWAY_ENVIRONMENT_ID': '7a940de4-9c13-411e-ad59-eb30ee42a9d4',
        'RAILWAY_SERVICE_ID': '128a61e8-a333-4c93-aa77-550d4e923495',
        'PORTWATCH_RELEASE_SHA': '3aa285903d795d785b562d44502b6f72d5bf6f8d',
    }.items():
        assert os.environ.get(key) == expected, key
    assert ROOT.is_mount() and ROOT.stat().st_dev != SCRATCH.stat().st_dev
    assert shutil.disk_usage(SCRATCH).free > 2 * 1024**3
    export_volume()


def export_volume():
    if hasattr(os, 'nice'):
        os.nice(10)
    initial = tree()
    emit({'type': 'begin', 'sourceSha': os.environ['PORTWATCH_RELEASE_SHA'],
          'deployment': os.environ.get('RAILWAY_DEPLOYMENT_ID'), 'root': str(ROOT),
          'startedAt': datetime.now(timezone.utc).isoformat(),
          'initialPaths': len(initial), 'sourceVolumeWrites': 0,
          'freeBefore': shutil.disk_usage(ROOT).free})
    wire = Frames()
    records, done, vanished = [], set(), set()
    with gzip.GzipFile(fileobj=wire, mode='wb', compresslevel=1, mtime=0) as zipped:
        with tarfile.open(fileobj=zipped, mode='w|', format=tarfile.PAX_FORMAT) as archive:
            for sweep in range(5):
                listing = initial if sweep == 0 else tree()
                databases = set()
                for relative, info in listing.items():
                    if stat.S_ISREG(info.st_mode) and relative not in done:
                        try:
                            with (ROOT / relative).open('rb') as reader:
                                if reader.read(16) == b'SQLite format 3\x00':
                                    databases.add(relative)
                        except FileNotFoundError:
                            pass
                ordered = sorted(listing, key=lambda r: (r.count('/'), r))
                for relative in ordered:
                    if relative in done:
                        continue
                    path = ROOT / relative
                    current = fingerprint(path)
                    if current is None:
                        vanished.add(relative)
                        continue
                    mode = current[3]
                    if stat.S_ISDIR(mode) or stat.S_ISLNK(mode):
                        member = archive.gettarinfo(str(path), arcname='state/' + relative)
                        archive.addfile(member)
                        record = {'path': relative, 'kind': 'directory' if member.isdir() else 'symlink',
                                  'mode': member.mode, 'uid': member.uid, 'gid': member.gid,
                                  'mtime': member.mtime}
                        if member.issym():
                            record['target'] = member.linkname
                        records.append(record)
                        done.add(relative)
                        continue
                    if not stat.S_ISREG(mode):
                        raise RuntimeError('Unsupported file type; refusing incomplete volume export')
                    # Keep each raw SQLite main/WAL/journal group adjacent and stable.
                    group = relative if relative in databases else None
                    if group is None and any(relative == db + suffix for db in databases
                                             for suffix in ('-wal', '-shm', '-journal')):
                        continue
                    paths = [relative]
                    if group:
                        paths += [group + suffix for suffix in ('-wal', '-journal', '-shm')]
                    work = Path(tempfile.mkdtemp(prefix='portwatch-full-', dir=SCRATCH)).resolve()
                    try:
                        copied, before = copy_stable(paths, work)
                        for source, target in copied.items():
                            if source in done:
                                raise RuntimeError('Duplicate archive member')
                            original = ROOT / source
                            metadata = original.stat() if fingerprint(original) == before[source] else listing.get(source)
                            # Inode/size/mtime during the stable copy are authoritative.
                            member = tarfile.TarInfo('state/' + source)
                            member.size = target.stat().st_size
                            member.mode = stat.S_IMODE(before[source][3])
                            member.mtime = before[source][2] / 1e9
                            member.uid = metadata.st_uid if metadata else os.getuid()
                            member.gid = metadata.st_gid if metadata else os.getgid()
                            with target.open('rb') as reader:
                                digest = hashlib.file_digest(reader, 'sha256').hexdigest()
                            with target.open('rb') as reader:
                                archive.addfile(member, reader)
                            records.append({'path': source, 'kind': 'file', 'bytes': member.size,
                                            'sha256': digest, 'mode': member.mode, 'uid': member.uid,
                                            'gid': member.gid, 'mtimeNs': before[source][2],
                                            'sqliteGroup': group, 'snapshotAt': datetime.now(timezone.utc).isoformat()})
                            done.add(source)
                    finally:
                        assert work.parent == SCRATCH and work.name.startswith('portwatch-full-')
                        shutil.rmtree(work)  # Only the new /tmp scratch directory.
                    if len(records) % 500 < 3:
                        emit({'type': 'progress', 'paths': len(records)})
                missing = set(tree()) - done
                if not missing:
                    break
            else:
                raise RuntimeError('Volume path set did not settle; refusing incomplete export')
    emit({'type': 'complete', 'finishedAt': datetime.now(timezone.utc).isoformat(),
          'records': records, 'archiveBytes': wire.size, 'archiveSha256': wire.hash.hexdigest(),
          'vanishedBeforeCapture': sorted(vanished - done), 'excludedScopes': [],
          'finalExistingPathsUncaptured': [], 'freeAfter': shutil.disk_usage(ROOT).free,
          'sourceVolumeFilesWritten': 0, 'sourceVolumeFilesDeleted': 0,
          'consistency': 'Stable per-file and SQLite main/sidecar groups; live rolling copy, not a global point-in-time snapshot.'})


if __name__ == '__main__':
    main()
