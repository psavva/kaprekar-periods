"""Weighted mean of n^(d/2) Pr(T | t) / D over widths n >= N0 (direct.csv)."""
import csv, json
import numpy as np
from model import settings, model
N0 = {6: 1000, 8: 2000, 10: 3000, 12: 1000, 14: 5000, 16: 5000}
coef = {(int(r['base']), int(r['period_divides'])): float(r['coefficient'])
        for r in csv.DictReader(open('Even-base-coefficients.csv'))}
data = {}
for r in csv.DictReader(open('direct.csv')):
    data.setdefault(int(r['base']), []).append((int(r['n']), int(r['samples']),
        {int(k): v for k, v in json.loads(r['period_counts']).items()}))
print('base,t,exponent,D,widths,samples,hits,ratio,ratio_se')
for B in sorted(data):
    L, ts = settings(B // 2); t = ts[0]; d = model(B // 2, t)[0]; D = coef[(B, t)]
    ys, ws, ns, K, H = [], [], [], 0, 0
    for n, k, c in sorted(data[B]):
        if n < N0[B]: continue
        h = sum(v for T, v in c.items() if t % T == 0)
        p = h / k; y = n ** (d / 2) * p / D; s = n ** (d / 2) * np.sqrt(p * (1 - p) / k) / D
        ys.append(y); ws.append(s ** -2); ns.append(n); K += k; H += h
    ys, ws = np.array(ys), np.array(ws)
    print(f'{B},{t},{d/2:g},{D:.6g},{min(ns)}-{max(ns)},{K:.2e},{H},{(ys*ws).sum()/ws.sum():.4f},{ws.sum()**-.5:.4f}')
