"""Check the two-stage designs in open_cap_designs.json in exact arithmetic.

Usage: python3 check_designs.py open_cap_designs.json
Standard library only. For each design it recomputes type I error at p0,
power at p1, expected sample size under p0 (EN0) and the maximum sample size,
checks the track rule, and compares EN0 with the reference value.
Design format (Kunzmann & Kieser 2016): stage 1 has n1 patients; after x1
responses the trial stops to accept (c = "inf"), stops to reject (c = "-inf"),
or continues to n_by_x1[x1] patients in total and rejects H0 when the total
number of responses exceeds c_by_x1[x1].
"""
import json, sys
from fractions import Fraction as F
from math import comb

def pmf(n, p, k):
    return comb(n, k) * p**k * (1 - p)**(n - k)

def reject_prob(x1, n1, n, c, p):
    if c == "inf":
        return F(0)
    if c == "-inf":
        return F(1)
    n2 = n - n1
    return sum(pmf(n2, p, k) for k in range(n2 + 1) if x1 + k > c)

def check(d):
    cell = dict(kv.split("=") for kv in d["cell"].split(","))
    p0 = F(cell["p0"]); p1 = p0 + F(cell["d"]); target = F(cell["pw"])
    g = d["design"]; n1 = g["n1"]; n = g["n_by_x1"]; c = g["c_by_x1"]
    r0 = [reject_prob(x, n1, n[x], c[x], p0) for x in range(n1 + 1)]
    alpha = sum(pmf(n1, p0, x) * r0[x] for x in range(n1 + 1))
    power = sum(pmf(n1, p1, x) * reject_prob(x, n1, n[x], c[x], p1) for x in range(n1 + 1))
    en0 = sum(pmf(n1, p0, x) * n[x] for x in range(n1 + 1))
    cont = [x for x in range(n1 + 1) if c[x] not in ("inf", "-inf")]
    track = {
        "unrestricted": True,
        "monotone_ce": all(r0[i] <= r0[i + 1] for i in range(n1)),
        "nonincreasing_n2": all(n[cont[i]] >= n[cont[i + 1]] for i in range(len(cont) - 1)),
    }[d["track"]]
    shape = len(n) == n1 + 1 == len(c) and all(
        (n[x] == n1) if c[x] in ("inf", "-inf") else (isinstance(c[x], int) and n[x] > n1)
        for x in range(n1 + 1))
    ok = (shape and alpha <= F(1, 20) and power >= target and max(n) <= d["cap"] and track
          and en0 < F(d["reference"]["ess0"]) and en0 == F(d["exact"]["en0"]))
    return ok, alpha, power, en0

data = json.load(open(sys.argv[1]))
fails = 0
for d in data["designs"]:
    ok, a, pw, en0 = check(d)
    fails += not ok
    print(f"{'PASS' if ok else 'FAIL'}  {d['challenge']}  alpha={float(a):.5f}  power={float(pw):.5f}  EN0={float(en0):.4f}  ref={float(F(d['reference']['ess0'])):.4f}")
print(f"VERDICT: {'PASS' if fails == 0 else 'FAIL'} ({len(data['designs']) - fails}/{len(data['designs'])})")
sys.exit(1 if fails else 0)
