"""One-off, exact-allowlist cleanup. Source DBs are never opened by SQLite.

Loaded with full_volume_remote.py helpers into a temporary operator namespace.
Planning is read-only. Apply requires a verified off-volume backup and history.
"""
from collections import Counter, defaultdict
import re
import sqlite3

OLD_SET = '.release-backups/20261112-133446-cargo-1154c2ea'
KEEP_SET = '.release-backups/20261114-170743-ui-3aa28590'
HEX = re.compile(rb'(?<![a-fA-F0-9])[a-fA-F0-9]{64}(?![a-fA-F0-9])')
ALLOWED = {'retire-old-full', 'raw-envelope-3d', 'raw-original-3d', 'duplicate-report-3d'}


def digest_file(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def safe_path(relative):
    path = ROOT / relative
    assert relative and not Path(relative).is_absolute() and '..' not in Path(relative).parts
    assert path.resolve().is_relative_to(ROOT.resolve())
    assert not any(parent.is_symlink() for parent in [path, *path.parents] if parent != ROOT.parent)
    return path


def verify_set(relative, signature):
    folder = safe_path(relative)
    rows = [{'path': p.relative_to(folder).as_posix(), 'bytes': p.stat().st_size,
             'sha256': digest_file(p)} for p in sorted(folder.rglob('*')) if p.is_file()]
    assert not any(p.is_symlink() for p in folder.rglob('*'))
    assert hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest() == signature
    actual = {r['path']: r for r in rows}
    declared = json.loads((folder / 'manifest.json').read_text())
    assert set(actual) == {r['path'] for r in declared} | {'manifest.json', 'restore-state.py'}
    for row in declared:
        assert all(actual[row['path']][k] == row[k] for k in ('bytes', 'sha256'))
    return rows


def copied_database(path, work):
    rel = path.relative_to(ROOT).as_posix()
    paths = [rel, rel + '-wal', rel + '-journal']
    copied, versions = copy_stable(paths, work)
    for source, target in copied.items():
        target.rename(work / ('database.sqlite3' + source[len(rel):]))
    return work / 'database.sqlite3', versions


def reference_closure():
    hashes, versions, collections, ids = set(), {}, {}, defaultdict(set)
    def remember(data):
        if isinstance(data, str):
            data = data.encode()
        if isinstance(data, bytes):
            hashes.update(hit.decode().lower() for hit in HEX.findall(data))
    for folder, dirs, files in os.walk(ROOT, followlinks=False):
        parent = Path(folder)
        dirs[:] = [d for d in dirs if not (parent / d).is_symlink()
                   and (parent / d).relative_to(ROOT).as_posix() not in ('.release-backups', 'current_environment/archive')]
        for name in files:
            path = parent / name
            if path.is_symlink() or not path.is_file():
                continue
            relative = path.relative_to(ROOT).as_posix()
            if relative.startswith('public_port_pilot/collection_runs/') or re.fullmatch(r'public_port_pilot/export-[^/]+\.json', relative):
                continue
            if name.endswith(('-shm', '-wal', '-journal')):
                continue  # Each WAL/journal is included in its database snapshot.
            with path.open('rb') as reader:
                is_database = reader.read(16) == b'SQLite format 3\x00'
            if is_database:
                work = Path(tempfile.mkdtemp(prefix='portwatch-reference-', dir=SCRATCH)).resolve()
                try:
                    copy, snapshot_versions = copied_database(path, work)
                    db = sqlite3.connect(copy)
                    try:
                        assert db.execute('PRAGMA quick_check').fetchall() == [('ok',)]
                        tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
                        for table in tables:
                            quoted = '"' + table.replace('"', '""') + '"'
                            columns = [r[1] for r in db.execute('PRAGMA table_info(' + quoted + ')')]
                            for row in db.execute('SELECT * FROM ' + quoted):
                                for value in row:
                                    remember(value)
                                if relative == 'public_port_pilot/public_ports.db':
                                    item = dict(zip(columns, row))
                                    if table == 'collections':
                                        collections[(item['port'], item['at'])] = json.loads(item['body'])
                                    if table in ('snapshots', 'cases', 'cohorts'):
                                        ids[table].add(item['id'])
                    finally:
                        db.close()
                    # Health/caches are scanned conservatively, but can tick freely.
                    if relative not in ('live/freshness.sqlite3', 'source-snapshots.sqlite3', 'live/source-snapshots.sqlite3'):
                        versions.update(snapshot_versions)
                finally:
                    assert work.parent == SCRATCH and work.name.startswith('portwatch-reference-')
                    shutil.rmtree(work)
            else:
                before = fingerprint(path)
                with path.open('rb') as reader:
                    tail = b''
                    while chunk := reader.read(1024 * 1024):
                        remember(tail + chunk)
                        tail = chunk[-256:]
                assert fingerprint(path) == before, 'Reference file changed; rerun read-only planning'
                # Latest pointers are rechecked before every raw deletion.
                if relative.startswith('current_environment/'):
                    versions[relative] = before
    return hashes, versions, collections, ids


def report_duplicate(path, obj, collections, ids):
    if path.parent.name == 'collection_runs':
        ports = obj.get('ports')
        return isinstance(ports, dict) and bool(ports) and all(
            collections.get((port, body.get('finishedAt'))) == body for port, body in ports.items())
    # Exports are derived workspaces; every represented canonical identity must remain.
    for field, table, key in [('snapshots', 'snapshots', 'snapshotId'), ('cases', 'cases', 'caseId'), ('cohorts', 'cohorts', 'cohortId')]:
        if field not in obj or any(row.get(key) not in ids[table] for row in obj[field]):
            return False
    return bool(obj.get('portCode') and obj.get('asOf'))


def refresh_changed_references(hashes, versions):
    """Union new references; never forget old pins or waive the stability check."""
    for attempt in range(4):
        changed = [r for r, before in versions.items() if fingerprint(ROOT / r) != before]
        if not changed:
            return
        weather_changed = any(r in ('public_weather_forecasts.sqlite3', 'public_weather_forecasts.sqlite3-wal',
                                    'public_weather_forecasts.sqlite3-journal') for r in changed)
        if weather_changed:
            work = Path(tempfile.mkdtemp(prefix='portwatch-reference-', dir=SCRATCH)).resolve()
            try:
                copied, current = copied_database(ROOT / 'public_weather_forecasts.sqlite3', work)
                db = sqlite3.connect(copied)
                try:
                    assert db.execute('PRAGMA quick_check').fetchall() == [('ok',)]
                    tables = [r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")]
                    for table in tables:
                        quote = '"' + table.replace('"', '""') + '"'
                        for row in db.execute('SELECT * FROM ' + quote):
                            for value in row:
                                if isinstance(value, str):
                                    value = value.encode()
                                if isinstance(value, bytes):
                                    hashes.update(hit.decode().lower() for hit in HEX.findall(value))
                finally:
                    db.close()
                versions.update(current)
            finally:
                assert work.parent == SCRATCH and work.name.startswith('portwatch-reference-')
                shutil.rmtree(work)
        for relative in changed:
            if relative.startswith('public_weather_forecasts.sqlite3'):
                continue
            assert relative.startswith('current_environment/') and relative.endswith('.json'), 'Another canonical store changed; retry planning'
            path = safe_path(relative)
            before = fingerprint(path)
            data = path.read_bytes()
            if fingerprint(path) != before:
                continue
            hashes.update(hit.decode().lower() for hit in HEX.findall(data))
            versions[relative] = before
    raise RuntimeError('Reference stores still changing; no runtime pruning is permitted')


def plan_cleanup(payload):
    if safe_path(OLD_SET).exists():
        old = verify_set(OLD_SET, payload['oldSignature'])
    else:
        # A second pass may finish the same CSV after the exact old set was retired.
        receipt = safe_path(payload['oldRetiredReceiptPath'])
        assert digest_file(receipt) == payload['oldRetiredReceiptSha256']
        previous = json.loads(receipt.read_text())
        old = [{key: (row[key].removeprefix(OLD_SET + '/') if key == 'path' else row[key])
                for key in ('path', 'bytes', 'sha256')} for row in previous['deleted'] if row['group'] == 'retire-old-full']
        assert len(old) == 5568
        assert hashlib.sha256(json.dumps(sorted(old, key=lambda r: r['path']), sort_keys=True).encode()).hexdigest() == payload['approvedOldListDigest']
        old = []
    verify_set(KEEP_SET, payload['keepSignature'])
    if old:
        assert hashlib.sha256(json.dumps(old, sort_keys=True).encode()).hexdigest() == payload['approvedOldListDigest']
    if payload.get('phase') == 'retire-only':
        assert old, 'The old full set must exist for its isolated retirement'
        return {'beforeFreeBytes': shutil.disk_usage(ROOT).free, 'candidates': [],
                'retireFiles': [{**r, 'path': OLD_SET + '/' + r['path'], 'group': 'retire-old-full'} for r in old],
                'skipped': [], 'referenceVersions': {}, 'latestReports': [],
                'aggregate': {'note': 'Only superseded verified backup files retired; runtime payloads and canonical records untouched.'}}
    hashes, versions, collections, ids = reference_closure()
    candidates, skipped = {}, []
    cutoff = time.time() - 3 * 86400
    for row in payload['candidates']:
        assert row['group'] in ALLOWED - {'retire-old-full'}
        relative = row['path']
        path = safe_path(relative)
        if not path.exists():
            skipped.append({'path': relative, 'reason': 'already absent'})
            continue
        before = fingerprint(path)
        if path.stat().st_mtime >= cutoff or digest_file(path) != row['sha256'] or path.stat().st_size != row['bytes']:
            skipped.append({'path': relative, 'reason': 'changed or not older than three days'})
            continue
        assert not relative.endswith(('.sqlite3', '.db', '-wal', '-shm', '-journal'))
        if row['group'].startswith('raw-'):
            assert path.parent == ROOT / 'current_environment/archive'
            assert path.suffix == ('.json' if row['group'] == 'raw-envelope-3d' else '.response')
            if row['group'] == 'raw-envelope-3d':
                try:
                    obj = json.loads(path.read_text())
                    assert isinstance(obj, dict) and obj.get('kind') and obj.get('fetchedAt')
                    # GDACS/hazard envelopes are intentionally global, with no port.
                    assert obj.get('portCode') or obj.get('kind') == 'hazards'
                    assert datetime.fromisoformat(obj['fetchedAt'].replace('Z', '+00:00')).timestamp() < cutoff
                except (ValueError, AssertionError):
                    skipped.append({'path': relative, 'reason': 'unclassifiable envelope; retain'})
                    continue
            if path.stem in hashes or row['sha256'] in hashes:
                skipped.append({'path': relative, 'reason': 'fresh canonical reference'})
                continue
        else:
            assert path.suffix == '.json' and (path.parent == ROOT / 'public_port_pilot/collection_runs'
                                             or path.parent == ROOT / 'public_port_pilot' and path.name.startswith('export-'))
            obj = json.loads(path.read_text())
            if not report_duplicate(path, obj, collections, ids):
                skipped.append({'path': relative, 'reason': 'canonical duplicate proof unavailable'})
                continue
        candidates[relative] = {**row, 'fingerprint': before}
    # Every retained envelope, including new files outside the allowlist, pins its originals.
    envelopes = {}
    for path in (ROOT / 'current_environment/archive').glob('*.json'):
        try:
            obj = json.loads(path.read_text())
        except ValueError:
            if path.stat().st_size:
                raise ValueError('Nonempty malformed retained envelope: raw pruning is unsafe')
            continue  # The known empty evidence files are never candidates.
        assert isinstance(obj, dict), 'Unknown retained envelope format; keep raw originals'
        envelopes[path.relative_to(ROOT).as_posix()] = obj
    changed = True
    while changed:
        changed = False
        for relative, obj in envelopes.items():
            if relative not in candidates:
                hashes.update(hit.decode().lower() for hit in HEX.findall(json.dumps(obj).encode()))
        for relative, row in list(candidates.items()):
            if row['group'].startswith('raw-') and (Path(relative).stem in hashes or row['sha256'] in hashes):
                skipped.append({'path': relative, 'reason': 'retained-envelope transitive reference'})
                candidates.pop(relative)
                changed = True
    # Preserve the latest report for every port in both generated-report families.
    latest = {}
    for path in list((ROOT / 'public_port_pilot/collection_runs').glob('*.json')) + list((ROOT / 'public_port_pilot').glob('export-*.json')):
        try:
            obj = json.loads(path.read_text())
            ports = obj.get('ports') or {obj['portCode']: obj}
            for port in ports:
                key = ('run' if path.parent.name == 'collection_runs' else 'export', port)
                if key not in latest or (path.stat().st_mtime_ns, path.name) > latest[key][0]:
                    latest[key] = ((path.stat().st_mtime_ns, path.name), path)
        except (ValueError, KeyError):
            continue
    for _, path in latest.values():
        relative = path.relative_to(ROOT).as_posix()
        if relative in candidates:
            candidates.pop(relative)
            skipped.append({'path': relative, 'reason': 'latest report for port'})
    refresh_changed_references(hashes, versions)
    changed = True
    while changed:
        changed = False
        for relative, obj in envelopes.items():
            if relative not in candidates:
                hashes.update(hit.decode().lower() for hit in HEX.findall(json.dumps(obj).encode()))
        for relative, row in list(candidates.items()):
            if row['group'].startswith('raw-') and (Path(relative).stem in hashes or row['sha256'] in hashes):
                candidates.pop(relative)
                skipped.append({'path': relative, 'reason': 'fresh end-of-audit reference'})
                changed = True
    aggregate = defaultdict(lambda: {'envelopes': 0, 'forecastRows': 0, 'units': [], 'issueTimes': [], 'checkTimes': []})
    for relative, row in candidates.items():
        if row['group'] == 'raw-envelope-3d':
            obj = envelopes[relative]
            key = '|'.join(str(obj.get(k) or 'global') for k in ('kind', 'portCode')) + '|' + obj['fetchedAt'][:10]
            value = aggregate[key]
            value['envelopes'] += 1
            value['forecastRows'] += len(obj.get('rows', []))
            for field, name in [('units', 'units'), ('availableAt', 'issueTimes'), ('lastSuccessfulCheckAt', 'checkTimes')]:
                item = obj.get(field)
                if item is not None and item not in value[name]:
                    value[name].append(item)
    collection_days = Counter(port + '|' + at[:10] for port, at in collections)
    return {'beforeFreeBytes': shutil.disk_usage(ROOT).free, 'candidates': list(candidates.values()),
            'retireFiles': [{**r, 'path': OLD_SET + '/' + r['path'], 'group': 'retire-old-full'} for r in old],
            'skipped': skipped, 'referenceVersions': versions, 'latestReports': [p.relative_to(ROOT).as_posix() for _, p in latest.values()],
            'aggregate': {'bySourcePortDay': dict(aggregate), 'canonicalCollectionsPerPortDay': dict(collection_days),
                          'attemptErrors429Fallbacks': 'Complete attempt history retained in live/freshness.sqlite3; successful envelopes alone do not establish attempt counts.'},
            'canonicalCollections': len(collections), 'plannedAt': datetime.now(timezone.utc).isoformat()}


def guarded_cleanup(payload, mode):
    for key, expected in {
        'RAILWAY_PROJECT_ID': '983b8896-688f-47ea-a693-6985e84ab03b',
        'RAILWAY_ENVIRONMENT_ID': '7a940de4-9c13-411e-ad59-eb30ee42a9d4',
        'RAILWAY_SERVICE_ID': '128a61e8-a333-4c93-aa77-550d4e923495',
        'PORTWATCH_RELEASE_SHA': '3aa285903d795d785b562d44502b6f72d5bf6f8d',
    }.items():
        assert os.environ.get(key) == expected
    assert ROOT.is_mount() and ROOT.stat().st_dev != SCRATCH.stat().st_dev
    if hasattr(os, 'nice'):
        os.nice(10)
    plan = plan_cleanup(payload)
    if mode == 'plan':
        print('PWCLEAN:' + json.dumps(plan, separators=(',', ':')))
        return
    assert mode == 'apply' and payload['backupLocallyVerified'] and payload['historyRecorded']
    assert re.fullmatch('[a-f0-9]{64}', payload['fullArchiveSha256'])
    selected = plan['retireFiles'] + plan['candidates']
    identity = sorted([{key: row[key] for key in ('path', 'bytes', 'sha256', 'group')} for row in selected], key=lambda row: row['path'])
    assert hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest() == payload['historySelectionDigest']
    # No production mutation until hashes, closure and rollback history all verify.
    for relative, version in plan['referenceVersions'].items():
        assert fingerprint(ROOT / relative) == tuple(version) if version else fingerprint(ROOT / relative) is None
    evidence = ROOT / 'retention-aggregates' / payload['operationId']
    evidence.mkdir(parents=True, exist_ok=False)
    aggregate_bytes = json.dumps(plan['aggregate'], sort_keys=True).encode()
    aggregate = evidence / 'daily-aggregates.json'
    aggregate.write_bytes(aggregate_bytes)
    assert aggregate.read_bytes() == aggregate_bytes
    journal = evidence / 'deleted-files.jsonl'
    deleted = []
    with journal.open('x') as history:
        for row in selected:
            if row['group'].startswith('raw-'):
                for relative, version in plan['referenceVersions'].items():
                    assert fingerprint(ROOT / relative) == tuple(version) if version else fingerprint(ROOT / relative) is None
            path = safe_path(row['path'])
            assert path.is_file() and path.stat().st_size == row['bytes'] and digest_file(path) == row['sha256']
            if row.get('fingerprint'):
                assert fingerprint(path) == tuple(row['fingerprint'])
            record = {'path': row['path'], 'bytes': row['bytes'], 'sha256': row['sha256'], 'group': row['group']}
            history.write(json.dumps({**record, 'event': 'before-unlink'}) + '\n')
            history.flush()
            os.fsync(history.fileno())
            path.unlink()  # Only this verified, explicitly approved file.
            history.write(json.dumps({**record, 'event': 'unlinked'}) + '\n')
            deleted.append(record)
        history.flush()
        os.fsync(history.fileno())
    old_folder = safe_path(OLD_SET)
    if old_folder.exists():
        for directory in sorted((p for p in old_folder.rglob('*') if p.is_dir()), key=lambda p: len(p.parts), reverse=True):
            directory.rmdir()  # Empty directories within the exact retired set only.
        old_folder.rmdir()
    result = {'beforeFreeBytes': plan['beforeFreeBytes'], 'afterFreeBytes': shutil.disk_usage(ROOT).free,
              'deleted': deleted, 'skipped': plan['skipped'], 'aggregatePath': str(aggregate),
              'aggregateSha256': digest_file(aggregate), 'keptFullSet': KEEP_SET,
              'noSqlMutations': True, 'noCheckpoint': True, 'noVacuum': True, 'noRepack': True}
    (evidence / 'receipt.json').write_text(json.dumps(result, indent=2))
    print('PWCLEAN:' + json.dumps(result, separators=(',', ':')))
