"""Check the simulation kernels: brute-force string subtraction vs kstep.py vs
kstep.c (ckstep.py), for bases 2 to 36 and degenerate inputs. Fixed seed;
inputs use integer operations only, so the output is platform independent.
Build first: cc -O2 -shared -fPIC -o libkstep.so kstep.c"""
import numpy as np
import kstep, ckstep


def brute(c):
    b = len(c)
    a = np.repeat(np.arange(b), c)
    diff = a[::-1] - a
    pos = np.flatnonzero(diff > 0)
    if len(pos) == 0:
        r = np.zeros(b, int); r[0] = len(a); return r
    diff[pos[-1]:-1] -= 1
    return np.bincount(diff % b, minlength=b)


rng = np.random.default_rng(20261219)
nsteps = nper = 0
for B in range(2, 37):
    for _ in range(300):
        # integer-only generation, so inputs are identical on every platform
        kind = rng.integers(4)
        if kind == 0: N = np.bincount(rng.integers(0, B, rng.integers(1, 600)), minlength=B)
        elif kind == 1: N = rng.integers(0, 4, B)
        elif kind == 2:  # skewed: minimum of k uniform digits, randomly relabelled
            n, k = rng.integers(1, 2000), rng.integers(2, 5)
            dig = rng.integers(0, B, (k, n)).min(0)
            N = np.bincount(rng.permutation(B)[dig], minlength=B)
        else:
            N = np.zeros(B, int); N[rng.choice(B, rng.integers(1, 3), replace=False)] = rng.integers(1, 9)
        if N.sum() == 0: continue
        h = tuple(int(x) for x in N)
        try: p = kstep.period(h, cap=5000)[0]
        except RuntimeError: p = None
        if p is not None:
            assert p == ckstep.periods(np.array([h]), cap=10**6)[0], (B, h); nper += 1
        H = [h]
        for _ in range(5):
            a = tuple(int(x) for x in brute(np.array(h)))
            assert a == kstep.step(h) == tuple(int(x) for x in ckstep.step(np.array(h))), (B, h)
            h = a; H.append(h)
        assert (ckstep.steps(np.array(H[:-1])) == np.array(H[1:])).all()
        nsteps += 5
print('steps agree', nsteps, 'periods agree', nper)
