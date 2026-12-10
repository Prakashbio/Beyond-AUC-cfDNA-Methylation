from pathlib import Path
import csv, collections
p=Path(__file__).with_name("evidence_matrix.csv")
with p.open(encoding="utf-8-sig") as f: rows=list(csv.DictReader(f))
assert len(rows)==21 and len({r["Publication"] for r in rows})==21
for i in range(1,14):
 d=f"D{i}"; c=collections.Counter(r[d] for r in rows); assert set(c)<=set(["Y","P","N","NR","NA"]) and sum(c.values())==21
 print(d, *(f"{k}={c[k]}" for k in ["Y","P","N","NR","NA"]))
