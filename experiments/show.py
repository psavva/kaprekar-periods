"""Summarise direct.py rows: n^(d/2) Pr(T | t) with binomial standard errors.
Usage: python show.py FILE.csv [t] [exponent]  (defaults t=1, exponent=1)"""
import csv, json, sys
t = int(sys.argv[2]) if len(sys.argv) > 2 else 1
ex = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
for B, n, pos, K, seed, c in (r for r in csv.reader(open(sys.argv[1])) if r[0] != 'base'):
    c = {int(k): v for k, v in json.loads(c).items()}; n, K = int(n), int(K)
    hits = sum(v for T, v in c.items() if t % T == 0)
    p = hits / K
    print(f'B={B} n={n:>7} pos={pos} hits={hits:>8}  n^{ex:g}*P(T|{t}) = {n**ex*p:.4f} +- {n**ex*(p*(1-p)/K)**.5:.4f}   {c}')
