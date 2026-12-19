"""Direct Monte Carlo of eventual Kaprekar periods for uniform random strings.

Independent of the histogram lemma and the Gaussian integral: each sample is a
multinomial digit histogram (uniform n-digit string, leading zeros kept, or a
uniform positive n-digit integer with --positive), iterated exactly until the
histogram trajectory repeats. The C kernel (kstep.c via ckstep.py) is checked
against kstep.py, which is checked against direct subtraction of sorted
strings; trajectories that exceed the C step cap fall back to kstep.py.

Usage: python direct.py BASE N SAMPLES [--positive] [--workers K] [--seed S]
Prints one CSV row: base,n,positive,samples,seed,{period: count} as JSON
"""
import argparse, csv, json, multiprocessing as mp, sys
import numpy as np
from kstep import period
from ckstep import periods

CHUNK = 1_000_000


def work(args):
    B, n, k, positive, ss = args
    rng = np.random.default_rng(ss)
    counts = {}
    done = 0
    while done < k:
        m = min(CHUNK, k - done)
        if positive:
            H = rng.multinomial(n - 1, np.ones(B) / B, size=m)
            H[np.arange(m), rng.integers(1, B, m)] += 1
        else:
            H = rng.multinomial(n, np.ones(B) / B, size=m)
        T = periods(H, cap=10000)
        bad = np.flatnonzero(T < 0)
        for r in bad:
            T[r] = period(H[r].tolist())[0]
        vals, cnt = np.unique(T, return_counts=True)
        for v, c in zip(vals.tolist(), cnt.tolist()):
            counts[v] = counts.get(v, 0) + c
        done += m
    return counts


def run(B, n, samples, positive=False, workers=16, seed=20261219):
    root = np.random.SeedSequence([seed, B, n, int(positive)])
    jobs = max(workers, samples // 20_000_000)
    sizes = [samples // jobs + (i < samples % jobs) for i in range(jobs)]
    args = [(B, n, s, positive, c) for s, c in zip(sizes, root.spawn(jobs))]
    total = {}
    with mp.Pool(workers) as pool:
        for c in pool.imap_unordered(work, args):
            for T, v in c.items():
                total[T] = total.get(T, 0) + v
    return dict(sorted(total.items()))


if __name__ == '__main__':
    a = argparse.ArgumentParser()
    a.add_argument('base', type=int)
    a.add_argument('n', type=int)
    a.add_argument('samples', type=int)
    a.add_argument('--positive', action='store_true')
    a.add_argument('--workers', type=int, default=16)
    a.add_argument('--seed', type=int, default=20261219)
    o = a.parse_args()
    c = run(o.base, o.n, o.samples, o.positive, o.workers, o.seed)
    csv.writer(sys.stdout, lineterminator='\n').writerow([o.base, o.n, int(o.positive), o.samples, o.seed, json.dumps(c)])
    sys.stdout.flush()
