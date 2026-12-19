"""Sweep of direct.py runs; appends to direct.csv and skips rows already there.
Usage: python sweep.py  (about 3e10 samples; ~45 min on 16 cores)"""
import csv, json, os
from direct import run
PLAN = [  # base, width, samples
    *[(6, n, 10**8) for n in (10**3, 10**4, 10**5, 10**6)],
    *[(B, n, k) for B in (8, 10) for n, k in ((1000, 10**8), (2000, 10**9), (3000, 10**9), (5000, 2 * 10**9),
                                             (10**4, 10**9), (2 * 10**4, 4 * 10**9), (3 * 10**4, 10**9))],
    *[(16, n, k) for n, k in ((1000, 10**8), (3000, 10**9), (5000, 2 * 10**9), (10**4, 10**9), (2 * 10**4, 4 * 10**9),
                              (3 * 10**4, 10**9))],
    (14, 1000, 10**9), (14, 2000, 2 * 10**9), (14, 5000, 4 * 10**9),
    (12, 1000, 2 * 10**9), (12, 1500, 4 * 10**9),
]
if __name__ == '__main__':
    path = 'direct.csv'
    done = set()
    if os.path.exists(path):
        done = {tuple(map(int, r[:4])) for r in csv.reader(open(path)) if r[0] != 'base'}
    else:
        open(path, 'w').write('base,n,positive,samples,seed,period_counts\n')
    for B, n, k in PLAN:
        if (B, n, 0, k) in done: continue
        c = run(B, n, k)
        with open(path, 'a') as f:
            csv.writer(f, lineterminator='\n').writerow([B, n, 0, k, 20261219, json.dumps(c)])
        print(B, n, k, c, flush=True)
