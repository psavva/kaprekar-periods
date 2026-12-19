"""Large-deviation rate of reaching a shorter period through the breakdown event.

Fluid trajectory: input fractions q, iterated exactly at width 1e12 (the
limit to 1e-12) until every pair count c_1..c_{m-1} is at least z. The
state then permutes, and the period divides t exactly when the pair counts
are constant on each orbit of P^t. We minimise KL(q || uniform) subject to
that equality (orbit spread <= tol), from many starts near the breakdown
minimiser. The result estimates the exponential rate of
Pr(T | t, breakdown).

The constraint set is not convex, so the minimum found is an upper bound on
the rate; repeated runs with different starts agree for decimal.

Usage: python ldp_hit.py BASE [starts]
"""
import sys
import numpy as np
from scipy.optimize import minimize
import kstep
from mechanism import predicted
from ldp import gz, rate
from model import orbits, settings


NBIG = 10**12


def final_state(q, maxit=60):
    """Exact trajectory at width 1e12 (the fluid limit to 1e-12) until every
    pair count c_1..c_{m-1} is at least z. Returns (c, z, steps, breakdown)
    where breakdown says whether the first output had some pair count <= z
    or differed from the lemma's formula."""
    B = len(q); m = B // 2; M = B - 1
    h = np.floor(q * NBIG).astype(np.int64); h[0] += NBIG - h.sum()
    s = tuple(int(x) for x in h)
    brk = None
    for k in range(maxit + 1):
        if k:
            c = np.array([(s[j] + s[M - j]) / 2 for j in range(m)]) / NBIG
            c[0] = s[0] / NBIG
            z = (s[M] - s[0]) / NBIG
            if k == 1:
                lem = predicted(np.array([h]))[0][0]
                brk = (c.min() - z, bool(np.abs(lem - np.array(s)).max() > 2))
            if c[1:].min() >= z - 1e-12:
                return c, z, k, brk
        s = kstep.step(s)
    return None


def spread(q, orb):
    r = final_state(q)
    if r is None:
        return 1.0
    c = r[0]
    return max(c[np.array(o)].max() - c[np.array(o)].min() for o in orb)


def in_breakdown(q):
    """>= 0 exactly when the input lies in the breakdown event."""
    r = final_state(q)
    if r is None:
        return 1.0
    gap, lemma_fails = r[3]
    return 1.0 if lemma_fails else -gap


if __name__ == '__main__':
    B = int(sys.argv[1]); starts = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    m = B // 2
    L, ts = settings(m); t = ts[0]; orb = orbits(m, t)
    IB, qstar, _ = rate(B)
    kl = lambda q: float(np.sum(q * np.log(B * q)))
    best = None
    rng = np.random.default_rng(0)
    for s in range(starts):
        if s % 3 == 0:    # near the breakdown minimiser, pushed further in
            q0 = 1 / B + (1.2 + 0.8 * rng.random()) * (qstar - 1 / B) + 0.01 / B * rng.standard_normal(B)
        elif s % 3 == 1:  # broader tilt along it
            q0 = 1 / B + (1.0 + 1.5 * rng.random()) * (qstar - 1 / B) + 0.02 / B * rng.standard_normal(B)
        else:             # random direction
            q0 = 1 / B + 0.15 / B * rng.standard_normal(B)
        q0 = np.clip(q0, 1e-4, None); q0 /= q0.sum()
        cons = [{'type': 'eq', 'fun': lambda q: q.sum() - 1},
                {'type': 'ineq', 'fun': lambda q: 1e-6 - spread(q, orb)},
                {'type': 'ineq', 'fun': lambda q: in_breakdown(q)}]
        res = minimize(kl, q0, constraints=cons, method='COBYLA',
                       options={'maxiter': 4000, 'rhobeg': 0.02 / B, 'tol': 1e-10})
        q = np.clip(res.x, 1e-12, None); q /= q.sum()
        if spread(q, orb) <= 1e-5 and in_breakdown(q) >= -1e-9 and (best is None or kl(q) < best[0]):
            best = (kl(q), q)
    I, q = best
    c, z, k, _ = final_state(q)
    print(f'B={B} t={t}: I_hit = {I:.6f} (= {I/IB:.2f} I_B), 1/I_hit = {1/I:.0f}; clipping steps {k}; '
          f'final pair counts*B = {np.round(c*B,4).tolist()} z*B = {z*B:.4f}; q*B = {np.round(q*B,4).tolist()}')
