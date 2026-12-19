"""Split the direct Monte Carlo by the event F where the lemma's dynamics can fail.

F holds when the first output differs from the lemma's formula, or some pair
count g_i (0 <= i < m) of the first output does not exceed z, the extra copies
of M. Off F the count permutation of the lemma applies from the first step.
Reports n^(d/2) Pr(T | t, not F), n^(d/2) Pr(T | t, F), Pr(F) and the
conditional rate Pr(T | t given F).

Usage: python mechanism.py BASE N SAMPLES
"""
import sys, multiprocessing as mp
import numpy as np
from ckstep import periods, steps
from model import settings, model


def predicted(H):
    """Vectorised lemma prediction of the first output; returns (out, g, z)."""
    m = H.shape[1] // 2
    l = np.cumsum(H[:, :m], 1)
    r = np.cumsum(H[:, ::-1][:, :m], 1)
    lo = np.minimum(l, r) - np.c_[np.zeros(len(H), int), np.maximum(l, r)[:, :-1]]
    w = np.abs(l - r)
    g = lo.copy()
    g[:, 1:] += w[:, -2::-1]
    y = np.zeros_like(g)
    for i in range(m):
        y[:, min(2 * i, 2 * m - 1 - 2 * i)] = g[:, i]
    out = np.c_[y, y[:, ::-1]]
    out[:, -1] += w[:, -1]
    return out, g, w[:, -1]


def work(args):
    B, n, k, t, ss = args
    rng = np.random.default_rng(ss)
    res = np.zeros(4, dtype=np.int64)  # hits&~F, hits&F, F, total
    done = 0
    while done < k:
        m = min(10**6, k - done)
        H = rng.multinomial(n, np.ones(B) / B, size=m)
        T = periods(H, cap=10**4)
        out, g, z = predicted(H)
        F = (g.min(1) <= z) | np.any(steps(H) != out, axis=1)
        hit = (T > 0) & (t % np.maximum(T, 1) == 0)
        res += [np.sum(hit & ~F), np.sum(hit & F), np.sum(F), m]
        done += m
    return res


if __name__ == '__main__':
    B, n, K = map(int, sys.argv[1:4])
    m = B // 2
    L, ts = settings(m)
    t = ts[0]
    d = model(m, t)[0]
    jobs = 64
    root = np.random.SeedSequence([7, B, n])
    with mp.Pool(16) as pool:
        r = sum(pool.map(work, [(B, n, K // jobs, t, s) for s in root.spawn(jobs)]))
    a, b, f, tot = r
    s = n ** (d / 2)
    print(f'B={B} n={n} samples={tot:.2e} t={t}: n^{d/2:g}P(hit, not F) = {s*a/tot:.4f} +- {s*np.sqrt(a)/tot:.4f}'
          f'  n^{d/2:g}P(hit, F) = {s*b/tot:.4f}  P(F) = {f/tot:.3e}'
          f'  P(hit | F) = {b/max(f,1):.3e}', flush=True)
