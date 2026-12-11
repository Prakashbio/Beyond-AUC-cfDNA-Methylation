#!/usr/bin/env python3
"""Verify the frozen scientific inventory, local links and file integrity.
Run from a clean toolkit checkout: python verify_toolkit.py
Python standard library only; Node.js is optional for JavaScript syntax checks.
No external requests or clinical validation are performed.
"""
import argparse
import csv
import hashlib
import json
import math
import re
import shutil
import subprocess
import tempfile
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent
RES = ROOT / "resources"
CODES = ("Y", "P", "N", "NR", "NA")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def csv_rows(name):
    with (RES / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=False)
        self.path = path
        self.ids = set()
        self.links = []
        self.scripts = []
        self.data = []
        self.script = None
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            require(a["id"] not in self.ids, f"Duplicate ID {a['id']} in {self.path.name}")
            self.ids.add(a["id"])
        for attr in ("href", "src", "data"):
            if attr in a and (attr != "data" or tag == "object"):
                self.links.append(a[attr])
        if tag == "script":
            self.script = (a, [])

    def handle_data(self, data):
        if self.script is not None:
            self.script[1].append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self.script is not None:
            a, chunks = self.script
            text = "".join(chunks)
            if a.get("id") == "data" and a.get("type") == "application/json":
                self.data.append(json.loads(text))
            elif "src" not in a:
                self.scripts.append(text)
            self.script = None


def verify_links(pages):
    by_path = {p.path.resolve(): p for p in pages}
    count = 0
    for p in pages:
        for raw in p.links:
            u = urlsplit(raw)
            if u.scheme or u.netloc:
                continue
            target = (p.path.parent / unquote(u.path)).resolve() if u.path else p.path.resolve()
            require(target.is_relative_to(ROOT), f"Link outside toolkit: {raw}")
            require(target.is_file(), f"Missing local target: {raw} in {p.path.name}")
            if u.fragment and target in by_path:
                require(unquote(u.fragment) in by_path[target].ids, f"Missing fragment: {raw}")
            count += 1
    print(f"PASS: {count} local links and fragments")


def verify_science(data):
    matrix = csv_rows("evidence_matrix.csv")
    codebook = csv_rows("domain_codebook.csv")
    require(len(codebook) == 14 and codebook[-1]["Domain"] == "Scope", "Expected 13 domains plus the Scope note")
    domains = codebook[:-1]
    decisions = csv_rows("source_decisions.csv")
    passport = csv_rows("validation_passport.csv")
    publications = csv_rows("core_publications.csv")
    timeline = csv_rows("timeline.csv")
    for key, rows in (("matrix", matrix), ("domains", domains), ("decisions", decisions),
                      ("passport", passport), ("publications", publications), ("timeline", timeline)):
        require(data[key] == rows, f"Embedded {key} differs from its CSV")
    require(len(matrix) == 21 and len(domains) == 13 and len(decisions) == 273, "Unexpected evidence dimensions")
    require(len(passport) == 19, "Unexpected passport field count")
    ids = {r["Reference"] for r in matrix}
    require(len(ids) == 21, "Duplicate publication identifiers")
    ds = [r["Domain"] for r in domains]
    require(ds == [f"D{i}" for i in range(1, 14)], "Invalid domain identifiers")
    cells = {(r["Reference"], d): r[d] for r in matrix for d in ds}
    require(all(v in CODES for v in cells.values()), "Unknown evidence code")
    ledger = {(r["Reference"], r["Domain"]): r["Current proposed code"] for r in decisions}
    require(len(ledger) == 273 and cells == ledger, "Ledger and matrix mismatch")
    counts = {r["Domain"]: r for r in csv_rows("domain_counts.csv")}
    require(set(counts) == set(ds), "Domain counts identifiers mismatch")
    for d in ds:
        c = Counter(r[d] for r in matrix)
        require(all(c[k] == int(counts[d][k]) for k in CODES), f"Domain counts mismatch: {d}")
        require(int(counts[d]["Total"]) == 21, f"Domain total mismatch: {d}")
    print("PASS: all six embedded datasets match CSV; 273 unique evidence cells, 13 domain distributions, 19 passport fields")


def verify_scenarios():
    for r in csv_rows("illustrative_operating_points.csv"):
        n, p, se, sp = (float(r[k]) for k in ("N", "prevalence", "sensitivity", "specificity"))
        tp, fp, tn, fn = n*p*se, n*(1-p)*(1-sp), n*(1-p)*sp, n*p*(1-se)
        expected = dict(expected_TP=tp, expected_FP=fp, expected_TN=tn, expected_FN=fn,
                        PPV=tp/(tp+fp), NPV=tn/(tn+fn), expected_positive_tests=tp+fp, FP_per_TP=fp/tp)
        for k, v in expected.items():
            require(math.isclose(float(r[k]), v, abs_tol=5.1e-8, rel_tol=1e-8), f"Scenario mismatch: {k}: {r}")
    print("PASS: illustrative scenario mathematics")


def verify_manifest():
    manifest = ROOT / "SHA256SUMS.txt"
    expected = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        h, name = line.split("  ", 1)
        require(re.fullmatch(r"[a-f0-9]{64}", h), f"Invalid checksum: {name}")
        require(name not in expected, f"Duplicate manifest entry: {name}")
        target = (ROOT / name).resolve()
        require(target.is_relative_to(ROOT) and target.is_file(), f"Invalid manifest path: {name}")
        require(hashlib.sha256(target.read_bytes()).hexdigest() == h, f"Checksum mismatch: {name}")
        expected[name] = h
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
              if p.is_file() and not any(part in (".git", "__pycache__", ".DS_Store") for part in p.relative_to(ROOT).parts)
              and p != manifest}
    require(set(expected) == actual, f"Manifest inventory differs: {sorted(set(expected) ^ actual)}")
    print(f"PASS: {len(expected)} SHA-256 file checksums and inventory")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skip-manifest", action="store_true", help="Use only during development before regenerating checksums")
    args = parser.parse_args()
    pages = [Page(ROOT / name) for name in ("index.html", "calculator.html")]
    require(len(pages[0].data) == 1, "Expected exactly one embedded scientific JSON block")
    verify_science(pages[0].data[0])
    verify_links(pages)
    verify_scenarios()
    if shutil.which("node"):
        with tempfile.TemporaryDirectory() as temp:
            for page in pages:
                for i, script in enumerate(page.scripts):
                    path = Path(temp) / f"{page.path.stem}_{i}.js"
                    path.write_text(script, encoding="utf-8")
                    subprocess.run(["node", "--check", str(path)], check=True)
        print("PASS: JavaScript syntax (Node.js)")
    else:
        print("SKIP: JavaScript syntax (Node.js not installed)")
    if not args.skip_manifest:
        verify_manifest()
    print("Static verification complete; live browser interaction and external DOI resolution are separate checks.")


if __name__ == "__main__":
    main()
