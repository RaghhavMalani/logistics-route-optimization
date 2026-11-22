"""Read-only storage metadata. Never checkpoint, vacuum, or open a writable DB.

SQLite is opened immutable so inspection cannot create WAL/SHM sidecars. Table
statistics describe the main database file and exclude uncheckpointed WAL rows.
No stored record bodies, credentials, or database bytes are emitted.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sqlite3
import time


def utc(value: float) -> str:
    return datetime.fromtimestamp(value, timezone.utc).isoformat()


def database_metadata(path: Path) -> dict:
    result = {"snapshotBasis": "immutable main file; live WAL excluded"}
    try:
        with sqlite3.connect(path.resolve().as_uri() + "?mode=ro&immutable=1", uri=True, timeout=1) as db:
            db.execute("PRAGMA query_only=ON")
            started = time.monotonic()
            db.set_progress_handler(lambda: int(time.monotonic() - started > 8), 10000)
            result.update({key: db.execute("PRAGMA " + key).fetchone()[0]
                           for key in ("page_size", "page_count", "freelist_count", "auto_vacuum", "user_version")})
            tables = db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name").fetchall()
            result["tables"] = []
            for (name,) in tables:
                quoted = '"' + name.replace('"', '""') + '"'
                table = {"name": name, "columns": [row[1] for row in db.execute("PRAGMA table_info(" + quoted + ")")]}
                table["rows"] = db.execute("SELECT COUNT(*) FROM " + quoted).fetchone()[0]
                result["tables"].append(table)
            try:
                result["pagesByObject"] = [dict(zip(("name", "bytes", "unusedBytes", "pages"), row))
                                           for row in db.execute("SELECT name,SUM(pgsize),SUM(unused),COUNT(*) FROM dbstat GROUP BY name ORDER BY SUM(pgsize) DESC")]
            except sqlite3.DatabaseError:
                result["pagesByObject"] = None
    except (sqlite3.DatabaseError, OSError) as error:
        result["errorType"] = type(error).__name__
    return result


def inspect(root: Path) -> dict:
    root = root.resolve()
    fs = os.statvfs(root)
    files, directories, links, errors, manifests = [], [], [], [], []
    for folder, child_dirs, names in os.walk(root, followlinks=False):
        parent = Path(folder)
        relative = parent.relative_to(root).as_posix()
        directories.append(relative)
        for name in list(child_dirs):
            path = parent / name
            if path.is_symlink():
                links.append(path.relative_to(root).as_posix())
                child_dirs.remove(name)
        for name in sorted(names):
            path = parent / name
            rel = path.relative_to(root).as_posix()
            if path.is_symlink():
                links.append(rel)
                continue
            try:
                stat = path.stat()
                if not path.is_file():
                    continue
                backup = any(part in (".release-backups", "backups") for part in path.relative_to(root).parts)
                row = {"path": rel, "bytes": stat.st_size, "allocatedBytes": stat.st_blocks * 512,
                       "modifiedAt": utc(stat.st_mtime), "backup": backup}
                if name.endswith(("-wal", "-shm", "-journal")):
                    row["kind"] = "sqlite-sidecar"
                else:
                    with path.open("rb") as stream:
                        sqlite = stream.read(16) == b"SQLite format 3\x00"
                    row["kind"] = "sqlite" if sqlite else "file"
                    if sqlite and not backup:
                        row["database"] = database_metadata(path)
                if backup and name == "manifest.json":
                    with path.open(encoding="utf-8") as stream:
                        content = json.load(stream)
                    if isinstance(content, list) and all(isinstance(item, dict) and "path" in item for item in content):
                        manifests.append({"path": rel, "files": [
                            {key: item[key] for key in ("path", "bytes", "sha256", "sqlite") if key in item}
                            for item in content]})
                files.append(row)
            except (OSError, ValueError) as error:
                errors.append({"path": rel, "errorType": type(error).__name__})
    return {"collectedAt": datetime.now(timezone.utc).isoformat(), "root": str(root),
            "freeBytes": fs.f_bavail * fs.f_frsize, "totalBytes": fs.f_blocks * fs.f_frsize,
            "files": files, "directories": sorted(directories), "symlinksNotFollowed": links,
            "errors": errors, "backupManifests": manifests,
            "readOnly": True, "sqliteBasis": "immutable main files only; no checkpoints or sidecar creation"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("/app/state"))
    args = parser.parse_args()
    print(json.dumps(inspect(args.root), separators=(",", ":")))
