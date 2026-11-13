"""Run the registered manuscript-only follow-up against frozen research artifacts."""

from __future__ import annotations

import argparse
from hashlib import sha256
from importlib.metadata import version
import json
from pathlib import Path
import subprocess
from time import perf_counter


ROOT = Path(__file__).resolve().parents[1]
PROTOCOL = "docs/DECISION_POLICY_GATE.md"
REGISTRATION = "577e5f68edb456e845a0552df8bdeb92e55e40fd"
FROZEN = "fde5182"
SEED = 20261112


def stable(data):
    return data.replace(b"\r\n", b"\n")


def registered(mode, output):
    def show(revision, file):
        return stable(subprocess.check_output(["git", "show", f"{revision}:{file}"], cwd=ROOT))

    subprocess.check_call(["git", "merge-base", "--is-ancestor", REGISTRATION, "HEAD"], cwd=ROOT)
    subprocess.check_call(["git", "diff", "--quiet", "HEAD", "--", "scripts", "src"], cwd=ROOT)
    protocol = stable((ROOT / PROTOCOL).read_bytes())
    protocol = protocol.split(b"\n## Port-approach value-of-forecast protocol", 1)[0].rstrip(b"\n") + b"\n"
    if protocol != show(REGISTRATION, PROTOCOL).rstrip(b"\n") + b"\n":
        raise ValueError("V3 preregistration has changed")
    names = ("data/e7-forecast-predictions.csv", "data/e7-forecast-metadata.json")
    if mode == "decisions":
        names += ("data/test-case-scores.csv", "data/e7-cargo-pairs.csv")
    for name in names:
        if stable((output / name).read_bytes()) != show(FROZEN, f"paper/{name}"):
            raise ValueError(f"Frozen v2 artifact has changed: {name}")
    return sha256(protocol).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("forecast", "decisions"))
    parser.add_argument("--output", type=Path, default=ROOT / "paper")
    args = parser.parse_args()
    output = args.output.resolve()
    protocol_hash = registered(args.mode, output)
    started = perf_counter()
    if args.mode == "forecast":
        from scripts import paper_v3_forecast

        paper_v3_forecast.run(output)
        names = ("v3-forecast-", "v3-rolling-")
        packages = ("numpy", "pandas", "scikit-learn")
    else:
        from scripts import paper_v3_decisions

        paper_v3_decisions.run(output, SEED)
        names = ("v3-sampler-", "v3-margin-", "v3-stress-")
        packages = ("numpy", "pandas", "scipy", "pydantic")
    path = output / "RUN_MANIFEST.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    manifest.setdefault("v3", {})[args.mode] = {
        "preregistrationCommit": REGISTRATION, "protocolSha256": protocol_hash, "frozen": FROZEN,
        "codeCommit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "seed": SEED, "dependencies": {package: version(package) for package in packages},
        "seconds": perf_counter() - started,
    }
    manifest["artifacts"].update({
        file.relative_to(output).as_posix(): sha256(stable(file.read_bytes())).hexdigest()
        for folder in ("tables", "data") for file in (output / folder).glob("v3-*.csv")
        if file.name.startswith(names)
    })
    path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
