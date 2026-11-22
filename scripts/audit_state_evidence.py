"""Read-only, metadata-only reference and age audit for a retention proposal."""
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sqlite3

root = Path('/app/state')
hashes = set()
hex64 = re.compile(rb'(?<![a-fA-F0-9])[a-fA-F0-9]{64}(?![a-fA-F0-9])')
scan_errors = []
selected = {'body', 'provenance', 'context', 'features', 'contributions', 'detail', 'evidence',
            'notes', 'observed_outcome', 'state', 'recommendation', 'audit', 'prediction_ids'}

def remember(value):
    if isinstance(value, str):
        hashes.update(match.decode().lower() for match in hex64.findall(value.encode()))


for path in root.rglob('*'):
    if not path.is_file() or path.is_symlink():
        continue
    rel = path.relative_to(root).as_posix()
    if any(part in ('backups', '.release-backups') for part in path.relative_to(root).parts):
        continue
    if path.suffix in ('.sqlite3', '.db') and not rel.startswith('live/data/') and path.name not in ('freshness.sqlite3', 'source-snapshots.sqlite3'):
        try:
            with sqlite3.connect(path.resolve().as_uri()+'?mode=ro&immutable=1', uri=True) as db:
                db.execute('PRAGMA query_only=ON')
                for (table,) in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'").fetchall():
                    quote = lambda name: '"'+name.replace('"', '""')+'"'
                    columns = [row[1] for row in db.execute('PRAGMA table_info('+quote(table)+')') if row[1] in selected]
                    if columns:
                        for row in db.execute('SELECT '+','.join(map(quote,columns))+' FROM '+quote(table)):
                            for value in row: remember(value)
        except (sqlite3.DatabaseError, OSError) as error:
            scan_errors.append({'path':rel,'errorType':type(error).__name__})
    elif rel.startswith('demo/') and path.name.endswith('-wal'):
        # Do not attach WAL to SQLite or create shared-memory files. These extra
        # hashes conservatively pin evidence visible as complete strings in WAL.
        with path.open('rb') as stream:
            tail = b''
            while chunk := stream.read(1024*1024):
                hashes.update(match.decode().lower() for match in hex64.findall(tail+chunk))
                tail = chunk[-256:]
    elif rel.startswith(('demo/', 'public_port_pilot/case_audits/', 'public_evidence_import/')) and path.suffix in ('.json', '.jsonl', '.md'):
        with path.open('rb') as stream:
            for line in stream:
                hashes.update(match.decode().lower() for match in hex64.findall(line))

archive = []
latest = []
for path in sorted((root/'current_environment').glob('*.json')):
    content = json.loads(path.read_text())
    latest.append({'path':path.relative_to(root).as_posix(), 'hashes':sorted({match.decode().lower() for match in hex64.findall(path.read_bytes())})})
    hashes.update(latest[-1]['hashes'])
for path in sorted((root/'current_environment/archive').glob('*.json')):
    try:
        obj = json.loads(path.read_text())
        if isinstance(obj, dict):
            row = {key:obj.get(key) for key in ('kind','portCode','fetchedAt','availableAt','snapshotId','responseSha256','lastSuccessfulCheckAt')}
            row.update({'path':path.relative_to(root).as_posix(),'bytes':path.stat().st_size,
                        'valuesDigest':hashlib.sha256(json.dumps({key:obj.get(key) for key in ('kind','portCode','rows','units','returnedGrid')},sort_keys=True).encode()).hexdigest()})
            archive.append(row)
    except (OSError,ValueError):
        scan_errors.append({'path':path.relative_to(root).as_posix(),'errorType':'InvalidArchiveMetadata'})
print(json.dumps({'collectedAt':datetime.now(timezone.utc).isoformat(),'referencedHashes':sorted(hashes),
                  'referenceScanErrors':scan_errors,'latestPointers':latest,'archiveMetadata':archive,
                  'referenceLimit':'Immutable main files plus conservative WAL text scan. Recheck references against a verified, WAL-inclusive critical backup before any deletion.'}, separators=(',',':')))
