"""Exact Kaprekar step on digit histograms, in O(B) time independent of width.

Columns are aligned left to right. The descending digit D(p) is nonincreasing
and the ascending digit A(p) nondecreasing, so diff(p)=D(p)-A(p) is
nonincreasing. With e the last column where diff>0, the output digit is
(diff(p)-[e<=p<n-1]) mod B. Both arrangements are piecewise constant, so the
output histogram is a sum over at most 2B segments.
"""


def step(N):
    B = len(N)
    n = sum(N)
    # run boundaries: descending uses digits B-1..0, ascending 0..B-1
    segs = []
    i, j = B - 1, 0  # current desc digit, asc digit
    ri, rj = N[B - 1], N[0]  # remaining length of current runs
    p = 0
    while p < n:
        while ri == 0:
            i -= 1
            ri = N[i]
        while rj == 0:
            j += 1
            rj = N[j]
        L = min(ri, rj)
        segs.append((p, p + L, i - j))
        p += L
        ri -= L
        rj -= L
    e = -1
    for s, t, d in segs:
        if d > 0:
            e = t - 1
    out = [0] * B
    if e < 0:  # all digits equal
        out[0] = n
        return tuple(out)
    for s, t, d in segs:
        if t <= e:
            out[d % B] += t - s
        elif t - 1 == e:  # last positive segment: borrow only into column e
            out[d % B] += t - 1 - s
            out[(d - 1) % B] += 1
        else:  # columns right of e: borrow in, except rightmost has none
            k = t - s
            if t == n:
                out[d % B] += 1
                k -= 1
            out[(d - 1) % B] += k
    return tuple(out)


def period(N, cap=100000):
    """Eventual period and transient length of the histogram trajectory."""
    seen = {}
    h = tuple(int(x) for x in N)
    k = 0
    while h not in seen:
        seen[h] = k
        h = step(h)
        k += 1
        if k > cap:
            raise RuntimeError("no cycle within cap")
    return k - seen[h], seen[h]
