"""Large-deviation rate of the breakdown event.

In the limit of digit fractions q = N/n, the lemma's first output has pair
counts g_i(q) and excess z(q) = |w_m(q)|, all piecewise linear in q. The
breakdown event is min_{0<=i<m} g_i <= z. By Cramer's theorem for the
multinomial, Pr(breakdown) = exp(-n I_B + o(n)) with
    I_B = min { KL(q || uniform) : min_i g_i(q) <= z(q) }.
Fixing the signs s_j of w_j makes every |w_j| = s_j w_j linear, so each
(sign pattern, binding index) gives a convex program. We solve all of them.

Usage: python ldp.py [BASE ...]   prints B, I_B, the minimiser and its g, z.
"""
import itertools, sys
import numpy as np
from scipy.optimize import minimize


def parts(q):
    m = len(q) // 2
    l = np.cumsum(q[:m]); r = np.cumsum(q[::-1][:m])
    return m, l, r, l - r


def gz(q):
    """Fluid lemma output: pair counts g_0..g_{m-1} and excess z."""
    m, l, r, w = parts(q)
    a = np.abs(w)
    lo = (l + r - a) / 2 - np.r_[0, ((l + r + a) / 2)[:-1]]
    g = lo.copy(); g[1:] += a[-2::-1]
    return g, a[-1]


def solve(B, s, i):
    m = B // 2
    def lin(q):  # same as gz with |w_j| replaced by s_j w_j
        _, l, r, w = parts(q)
        a = s * w
        lo = (l + r - a) / 2 - np.r_[0, ((l + r + a) / 2)[:-1]]
        g = lo.copy(); g[1:] += a[-2::-1]
        return g, a
    cons = [{'type': 'eq', 'fun': lambda q: q.sum() - 1},
            {'type': 'ineq', 'fun': lambda q: lin(q)[1]},               # s_j w_j >= 0
            {'type': 'ineq', 'fun': lambda q: lin(q)[1][-1] - lin(q)[0][i]}]  # z >= g_i
    f = lambda q: float(np.sum(q * np.log(B * q)))
    jac = lambda q: np.log(B * q) + 1
    best = None
    for start in range(3):
        rng = np.random.default_rng(start)
        q0 = np.ones(B) / B * (1 + 0.3 * rng.standard_normal(B)) if start else np.ones(B) / B
        q0 = np.clip(q0, 1e-3, None); q0 /= q0.sum()
        res = minimize(f, q0, jac=jac, constraints=cons, method='SLSQP',
                       bounds=[(1e-12, 1)] * B, options={'ftol': 1e-14, 'maxiter': 500})
        if res.success and (best is None or res.fun < best.fun):
            g, z = gz(res.x)
            if g.min() <= z + 1e-9:  # feasible for the true (absolute-value) event
                best = res
    return best


def rate(B):
    m = B // 2
    best = None
    for s in itertools.product([1, -1], repeat=m):
        for i in range(m):
            res = solve(B, np.array(s), i)
            if res is not None and (best is None or res.fun < best[0]):
                best = (res.fun, res.x, i)
    return best


if __name__ == '__main__':
    for B in map(int, sys.argv[1:] or ['6', '8', '10', '12', '14', '16']):
        I, q, i = rate(B)
        g, z = gz(q)
        print(f'B={B} I_B={I:.6f} 1/I_B={1/I:.1f} binding g_{i}; minimiser q*B = {np.round(q*B,4).tolist()}'
              f' g*B = {np.round(g*B,4).tolist()} z*B = {z*B:.4f}', flush=True)
