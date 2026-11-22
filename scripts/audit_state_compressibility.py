"""Estimate gzip level-1 sizes in RAM, without creating any backup or file."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import zlib

root = Path('/app/state')
os.nice(10)
rows = []
for directory, folders, files in os.walk(root, followlinks=False):
    parent = Path(directory)
    folders[:] = [name for name in folders if not (parent/name).is_symlink()]
    if parent == root/'.release-backups':
        folders[:] = [name for name in folders if name == '20261114-170743-ui-3aa28590']
    for name in files:
        path = parent/name
        if not path.is_file() or path.is_symlink():
            continue
        before = path.stat()
        compressor = zlib.compressobj(level=1, wbits=31)
        length = 0
        with path.open('rb') as stream:
            while chunk := stream.read(1024*1024):
                length += len(compressor.compress(chunk))
        length += len(compressor.flush())
        after = path.stat()
        rows.append({'path':path.relative_to(root).as_posix(),'bytes':before.st_size,
                     'gzipLevel1Bytes':length,
                     'changedDuringRead':before.st_size != after.st_size or before.st_mtime_ns != after.st_mtime_ns})
print(json.dumps({'collectedAt':datetime.now(timezone.utc).isoformat(),'files':rows,
                  'estimateOnly':True,'backupCreated':False,'productionFilesWritten':False,
                  'note':'In-memory compressibility of current bytes, not a verified WAL-inclusive SQLite backup.'},separators=(',',':')))
