"""Check the manuscript's numeric ledger against committed results."""

from __future__ import annotations

import argparse
import csv
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN, localcontext
from functools import cache
import io
import json
from pathlib import Path
import re
import subprocess


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
# Presentation units and precision. Fixed nominal percentages use percent:0.
DISPLAY_FORMATS = {
    "error": (Decimal("1"), 2),
    "percent": (Decimal("100"), 1),
    "usd": (Decimal("1"), 0),
    "basis-points": (Decimal("10000"), 1),
}
CLAIM = re.compile(r"\\claim\{([A-Za-z][A-Za-z0-9-]*)\}")


def normalized(data):
    return data.replace(b"\r\n", b"\n")


@cache
def evidence(relative):
    source = ROOT / relative
    if not source.is_relative_to(ROOT) or ".." in source.parts:
        raise ValueError(f"Evidence must be inside the repository: {relative}")
    committed = subprocess.check_output(["git", "show", f"HEAD:{relative}"], cwd=ROOT)
    if normalized(committed) != normalized(source.read_bytes()):
        raise ValueError(f"Evidence differs from HEAD: {relative}")
    text = committed.decode("utf-8-sig")
    if source.suffix == ".csv":
        return list(csv.DictReader(io.StringIO(text)))
    if source.suffix == ".json":
        return json.loads(text)
    raise ValueError(f"Unsupported evidence format: {relative}")


def source_value(relative, selector, column):
    data = evidence(relative)
    if isinstance(data, list):
        filters = [tuple(clause.split("=", 1)) for clause in selector.split(";")]
        rows = [row for row in data if all(row[key] == value for key, value in filters)]
        if len(rows) != 1:
            raise ValueError(f"{relative} has {len(rows)} rows for {selector}")
        return rows[0][column]
    for key in f"{selector}.{column}".strip(".").split("."):
        data = data[int(key)] if isinstance(data, list) else data[key]
    return data


def present(value, spec):
    if spec == "literal":
        return str(value)
    with localcontext() as context:
        context.rounding = ROUND_HALF_EVEN
        number = Decimal(str(value))
        if spec in {"percent-floor", "percent-ceil"}:
            context.rounding = ROUND_FLOOR if spec == "percent-floor" else ROUND_CEILING
            scale, precision = Decimal("100"), 0
        elif spec in DISPLAY_FORMATS:
            scale, precision = DISPLAY_FORMATS[spec]
        else:
            kind, places = spec.split(":", 1)
            precision = int(places)
            if kind == "scientific":
                coefficient, exponent = format(number, f".{precision}e").split("e")
                return rf"{coefficient}\times 10^{{{int(exponent)}}}"
            transforms = {"number": Decimal("1"), "percent": Decimal("100"), "thousands": Decimal(".001")}
            scale = transforms[kind]
        adjusted = (number * scale).quantize(Decimal(1).scaleb(-precision))
        if adjusted.is_zero():
            adjusted = abs(adjusted)
        return f"{adjusted:,.{precision}f}"


def records(ledger="CLAIMS.md"):
    rows = {}
    for line in (HERE / ledger).read_text(encoding="utf-8").splitlines():
        if not line.startswith("| "):
            continue
        fields = [field.strip().strip(chr(96)) for field in line.strip("|").split("|")]
        key, path, selector, column, spec, displayed, exact = fields
        if key == "Claim":
            continue
        if key in rows:
            raise ValueError(f"Duplicate claim ID {key}")
        source = source_value(path, selector, column)
        if str(source) != exact:
            raise ValueError(f"{key}: exact ledger value {exact} differs from {source}")
        actual = present(source, spec)
        if actual != displayed:
            raise ValueError(f"{key}: ledger has {displayed}, source produces {actual}")
        if not re.fullmatch(
            r"(?:[-0-9.,]+(?:\\times 10\^\{[-+]?\d+\})?|(?:cargo|vessel)-\d+)", actual,
        ):
            raise ValueError(f"{key}: unsupported numeric display {actual}")
        rows[key] = actual
    return rows


def manuscript_claims(source, values_file="claims-values.tex"):
    preamble, document = source.split(r"\begin{document}", 1)
    macro = r"\newcommand{\claim}[1]{\csname paperclaim@#1\endcsname}"
    if preamble.count(macro) != 1 or preamble.count(r"\input{" + values_file + "}") != 1:
        raise ValueError("The manuscript must use the checked TeX values")
    document = re.sub(r"(?<!\\)%[^\n]*", "", document)
    ids = set(CLAIM.findall(document))
    body = CLAIM.sub("", document)
    # Labels, citations, paths, TeX sizing, and named experiments/rules are
    # identifiers. A numerical claim in prose, a caption, or math is not.
    body = re.sub(
        r"\\(?:label|ref|cite|eqref|includegraphics|input|path|bibliography|bibliographystyle|IEEEtriggeratref)"
        r"(?:\[[^\]]*\])?\{[^{}]*\}", "", body,
    )
    body = re.sub(r"\\texttt\{-\{\}-(?:e7|all|regime)\}", "", body)
    body = re.sub(r"\\multicolumn\{\d+\}", "", body)
    body = re.sub(r"\b(?:E[1-7]|R[1-5]|RQ[1-3]|S10|ERA5)\b", "", body)
    # Exempt standalone algebraic constants inside math only. Fractions,
    # decimals, percentages and all other numbers still require a ledger key.
    math = re.compile(
        r"\\\(.*?\\\)|\\\[.*?\\\]|"
        r"\\begin\{equation\}.*?\\end\{equation\}|\$[^$\n]*\$", re.DOTALL
    )
    constants = re.compile(r"(?<!\w)(?<!\d[.,])(?<!\.)(?:8760|24|2|1|0)(?!\w|[.,]\d|\\%)")
    body = math.sub(lambda match: constants.sub("", match.group()), body)
    if match := re.search(r"\d", body):
        i = match.start()
        raise ValueError(f"Untracked number in manuscript: {body[max(0, i - 25):i + 25]!r}")
    return ids


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-values", action="store_true", help="Refresh the checked TeX values from the ledger")
    args = parser.parse_args()
    check_document("paper.tex", "CLAIMS.md", "claims-values.tex", args.write_values)
    if (HERE / "supplement.tex").exists():
        check_document("supplement.tex", "SUPPLEMENT_CLAIMS.md", "supplement-values.tex", args.write_values)


def check_document(manuscript, ledger, values_file, write_values):
    rows = records(ledger)
    document = (HERE / manuscript).read_text(encoding="utf-8")
    used = manuscript_claims(document, values_file)
    if set(rows) != used:
        raise ValueError(f"Unmapped claims: {sorted(used - rows.keys())}; unused rows: {sorted(rows.keys() - used)}")
    generated = "% Generated by check_claims.py from " + ledger + " and committed results.\n" + "".join(
        rf"\expandafter\def\csname paperclaim@{key}\endcsname{{{value}}}" + "\n"
        for key, value in rows.items()
    )
    output = HERE / values_file
    if write_values:
        output.write_text(generated, encoding="utf-8", newline="\n")
    if output.read_text(encoding="utf-8") != generated:
        raise ValueError("Generated TeX numbers differ from the checked sources")
    print(f"PASS: {len(rows)} numeric claims verified against committed sources for {manuscript}.")


if __name__ == "__main__":
    main()
