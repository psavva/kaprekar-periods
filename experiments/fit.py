"""Compare direct Monte Carlo (direct.csv) with the Gaussian coefficients.

For each base, the leading divisor t and rank d come from model.py. Fits
n^(d/2) Pr(T | t) = D + a n^(-1/2) [+ b n^(-1)] by weighted least squares
over widths n >= NMIN[B], and reports the intercept beside D_{B,t} from
Even-base-coefficients.csv.
"""
import csv, json
import numpy as np
from model import settings, model

NMIN = {6: 1000, 8: 2000, 10: 2000, 12: 1000, 14: 1000, 16: 3000}
coef = {(int(r['base']), int(r['period_divides'])): float(r['coefficient'])
        for r in csv.DictReader(open('Even-base-coefficients.csv'))}
rows = {}
for r in csv.DictReader(open('direct.csv')):
    B, n, K = int(r['base']), int(r['n']), int(r['samples'])
    c = {int(k): v for k, v in json.loads(r['period_counts']).items()}
    rows.setdefault(B, []).append((n, K, c))

for B in sorted(rows):
    m = B // 2
    L, ts = settings(m)
    t = ts[0]
    d = model(m, t)[0]
    D = coef[(B, t)]
    print(f'\nBase {B}: typical period {L}, leading divisor t={t}, rank {d}, '
          f'law n^-{d/2:g}, D = {D:.6g}')
    pts = []
    for n, K, c in sorted(rows[B]):
        hits = sum(v for T, v in c.items() if t % T == 0)
        eq = c.get(t, 0)
        p = hits / K
        y, s = n ** (d / 2) * p, n ** (d / 2) * np.sqrt(p * (1 - p) / K)
        other = {T: v for T, v in c.items() if T != L and t % T}
        print(f'  n={n:>7} samples={K:.0e} hits={hits:>8}  n^{d/2:g}P(T|{t}) = {y:.4f} +- {s:.4f}'
              f'  ratio to D = {y/D:.4f}   P(T={t}) share {eq/max(hits,1):.4f}'
              + (f'  other periods {other}' if other else ''))
        if n >= NMIN.get(B, 0) and hits > 0:
            pts.append((n, y, s))
    for k in (2, 3):
        if len(pts) < k + 1:
            continue
        n, y, s = map(np.array, zip(*pts))
        X = np.vstack([n ** (-j / 2) for j in range(k)]).T
        W = 1 / s
        beta, *_ = np.linalg.lstsq(X * W[:, None], y * W, rcond=None)
        cov = np.linalg.inv((X * W[:, None]).T @ (X * W[:, None]))
        chi2 = float(((X @ beta - y) * W) @ ((X @ beta - y) * W))
        print(f'  fit with {k} terms over n >= {NMIN.get(B, 0)}: intercept {beta[0]:.4f} +- '
              f'{np.sqrt(cov[0, 0]):.4f} (D = {D:.4f}), n^-1/2 coefficient {beta[1]:.3f}'
              f' +- {np.sqrt(cov[1, 1]):.3f}, chi2/dof = {chi2:.2f}/{len(n) - k}')
