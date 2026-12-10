from pathlib import Path
from collections import Counter
import csv
p=Path(__file__).parent
def read(n):
    with (p/n).open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))
m=read("evidence_matrix.csv");l=read("source_decisions.csv");c=read("domain_counts.csv")
assert len(m)==21 and len(l)==273 and len(c)==13
assert len({(r["Reference"],r["Domain"]) for r in l})==273
assert all(r["Rationale"] and r["PDF pages"] for r in l)
look={(r["Reference"],r["Domain"]):r["Current proposed code"] for r in l}
for d in c:
    k=d["Domain"];v=Counter(r[k] for r in m)
    assert all(r[k]==look[r["Reference"],k] for r in m)
    assert all(v[x]==int(d[x]) for x in ["Y","P","N","NR","NA"]) and sum(v.values())==21
print("PASS: 273 proposed cells and all 13 totals agree.")
