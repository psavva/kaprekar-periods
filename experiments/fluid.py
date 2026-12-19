"""Width-free (fluid) Kaprekar step on symmetric histograms.

A symmetric state has c_j copies of each digit j and M-j (0 <= j < m) plus z
further copies of M. Let D be the descending arrangement of the symmetric
part, on [0, 2C) with C = sum c_j, made of blocks I_d of digit d. The full
descending string is M^z D and the ascending one is (M - D) M^z, so column p
has difference
    D(p)                    for 0 <= p < z,
    D(p) + D(p - z) - M     for z <= p < 2C,
    D(p - z) - M            for 2C <= p < 2C + z,
(when z > 2C the columns 2C <= p < z have difference 0),
and gives digit v if v > 0 and v + M otherwise, apart from the single column
where borrowing starts and the last column. The output histogram is therefore
a sum of overlaps |I_d cap (I_d' + z)| of the block partition with its own
shift by z. With z below every c_j only d' = d and adjacent blocks overlap,
which is the doubling permutation of the lemma.

step(c, z) returns the output's full histogram (length B, floats).
"""
import numpy as np


def blocks(c):
    m = len(c); B = 2 * m; M = B - 1
    lengths = [c[min(d, M - d)] for d in range(M, -1, -1)]  # digits M..0
    edges = np.r_[0, np.cumsum(lengths)]
    return [(M - k, edges[k], edges[k + 1]) for k in range(B)]  # (digit, start, end)


def step(c, z):
    c = np.asarray(c, float); m = len(c); B = 2 * m; M = B - 1
    bl = blocks(c); C2 = bl[-1][2]
    out = np.zeros(B)
    def put(v, length):
        if length > 0:
            out[v if v > 0 else v + M] += length
    for d, a, b in bl:
        put(d, min(b, z) - min(a, z))                       # columns p < z
        out[d] += max(0.0, max(b + z, C2) - max(a + z, C2))  # columns p >= 2C: digit D(p-z), 0 included
        for d2, a2, b2 in bl:                                # z <= p < 2C, p in I_d, p - z in I_d2
            lo = max(a, a2 + z, z); hi = min(b, b2 + z, C2)
            put(d + d2 - M, hi - lo)
    out[M] += max(0.0, z - C2)  # z > 2C: columns 2C <= p < z have difference 0
    return out


def pairs(h):
    """Symmetric coordinates (c, z) of a histogram, averaging any small asymmetry."""
    B = len(h); m = B // 2; M = B - 1
    c = np.array([(h[j] + h[M - j]) / 2 for j in range(m)], float)
    z = h[M] - h[0]
    c[0] = h[0]
    return c, z
