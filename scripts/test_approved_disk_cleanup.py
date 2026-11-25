"""Local fixtures for the production cleanup safety boundaries, no network."""
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time
import unittest


class CleanupSafety(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix='approved-cleanup-fixture-')
        self.root = Path(self.temporary.name)
        scripts = Path(__file__).parent
        self.ns = {'__name__': 'retention_fixture'}
        for name in ('full_volume_remote.py', 'approved_disk_cleanup.py'):
            exec((scripts / name).read_text(encoding='utf-8'), self.ns)
        self.ns['ROOT'] = self.root
        self.archive = self.root / 'current_environment/archive'
        self.archive.mkdir(parents=True)
        (self.root / 'public_port_pilot/collection_runs').mkdir(parents=True)
        (self.root / self.ns['OLD_SET']).mkdir(parents=True)
        self.ns['verify_set'] = lambda *args: []
        self.ns['reference_closure'] = lambda: (set(), {}, {}, {'snapshots': set(), 'cases': set(), 'cohorts': set()})

    def tearDown(self):
        self.temporary.cleanup()

    def candidate(self, path, obj, group, age=7):
        content = json.dumps(obj).encode() if isinstance(obj, dict) else obj
        path.write_bytes(content)
        os.utime(path, (time.time() - age * 86400,) * 2)
        return {'path': path.relative_to(self.root).as_posix(), 'bytes': len(content),
                'sha256': hashlib.sha256(content).hexdigest(), 'group': group}

    def plan(self, rows):
        return self.ns['plan_cleanup']({'oldSignature': 'fixture', 'keepSignature': 'fixture',
            'approvedOldListDigest': hashlib.sha256(json.dumps([], sort_keys=True).encode()).hexdigest(), 'candidates': rows})

    def test_pins_transitive_originals_and_latest_reports_are_retained(self):
        self.ns['reference_closure'] = lambda: ({'a' * 64}, {}, {}, {'snapshots': set(), 'cases': set(), 'cohorts': set()})
        envelope = {'kind': 'marine', 'portCode': 'INBOM', 'fetchedAt': '2026-11-01T00:00:00Z', 'rows': []}
        pinned = self.candidate(self.archive / ('a' * 64 + '.json'), envelope, 'raw-envelope-3d')
        eligible = self.candidate(self.archive / ('b' * 64 + '.json'), envelope, 'raw-envelope-3d')
        original = self.candidate(self.archive / ('c' * 64 + '.response'), b'payload', 'raw-original-3d')
        (self.archive / 'retained.json').write_text(json.dumps({'responseSha256': 'c' * 64}))
        report = {'portCode': 'INBOM', 'asOf': '2026-11-01', 'snapshots': [], 'cases': [], 'cohorts': []}
        older = self.candidate(self.root / 'public_port_pilot/export-INBOM-1.json', report, 'duplicate-report-3d', 8)
        newest = self.candidate(self.root / 'public_port_pilot/export-INBOM-2.json', report, 'duplicate-report-3d', 7)
        sentinel = self.root / 'canonical.txt'
        sentinel.write_text('never delete')
        rows = [pinned, eligible, original, older, newest]
        plan = self.plan(rows)
        self.assertEqual({r['path'] for r in plan['candidates']}, {eligible['path'], older['path']})
        self.assertTrue(all((self.root / r['path']).exists() for r in rows))
        self.assertEqual(sentinel.read_text(), 'never delete')

    def test_global_hazards_are_valid_but_unknown_portless_marine_is_retained(self):
        rows = [self.candidate(self.archive / (str(i) * 64 + '.json'),
                {'kind': kind, 'portCode': None, 'fetchedAt': '2026-11-01T00:00:00Z', 'rows': []},
                'raw-envelope-3d') for i, kind in enumerate(('hazards', 'marine'))]
        self.assertEqual([r['path'] for r in self.plan(rows)['candidates']], [rows[0]['path']])

    def test_changed_payload_is_not_deleted_under_an_old_hash(self):
        path = self.archive / ('a' * 64 + '.response')
        row = self.candidate(path, b'old', 'raw-original-3d')
        path.write_bytes(b'new')
        self.assertEqual(self.plan([row])['candidates'], [])
        self.assertEqual(path.read_bytes(), b'new')

    def test_end_of_audit_refresh_adds_new_pointer_pin(self):
        path = self.root / 'current_environment/hazards.json'
        path.write_text('{}')
        versions = {'current_environment/hazards.json': self.ns['fingerprint'](path)}
        path.write_text(json.dumps({'snapshotId': 'e' * 64}))
        hashes = {'f' * 64}
        self.ns['refresh_changed_references'](hashes, versions)
        self.assertEqual(hashes, {'e' * 64, 'f' * 64})
        self.assertEqual(versions['current_environment/hazards.json'], self.ns['fingerprint'](path))

    def test_unhandled_canonical_store_change_stops_pruning(self):
        path = self.root / 'critical.sqlite3'
        path.write_bytes(b'old')
        versions = {'critical.sqlite3': self.ns['fingerprint'](path)}
        path.write_bytes(b'new content')
        with self.assertRaisesRegex(AssertionError, 'canonical store changed'):
            self.ns['refresh_changed_references'](set(), versions)


if __name__ == '__main__':
    unittest.main()
