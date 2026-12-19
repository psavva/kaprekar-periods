/* Exact Kaprekar step on digit histograms (C port of kstep.py) and Brent
   cycle detection. Build: cc -O2 -shared -fPIC -o libkstep.so kstep.c */
#include <stdint.h>
#include <string.h>

#define MAXB 64

static void step(const int64_t *N, int B, int64_t *out) {
    int64_t n = 0;
    for (int i = 0; i < B; i++) n += N[i];
    int64_t s[2 * MAXB], t[2 * MAXB];
    int d[2 * MAXB], k = 0;
    int i = B - 1, j = 0;
    int64_t ri = N[B - 1], rj = N[0], p = 0;
    while (p < n) {
        while (ri == 0) ri = N[--i];
        while (rj == 0) rj = N[++j];
        int64_t L = ri < rj ? ri : rj;
        s[k] = p; t[k] = p + L; d[k] = i - j; k++;
        p += L; ri -= L; rj -= L;
    }
    int64_t e = -1;
    for (int q = 0; q < k; q++) if (d[q] > 0) e = t[q] - 1;
    memset(out, 0, B * sizeof(int64_t));
    if (e < 0) { out[0] = n; return; }
    for (int q = 0; q < k; q++) {
        int a = ((d[q] % B) + B) % B, b = ((d[q] - 1) % B + B) % B;
        if (t[q] <= e) out[a] += t[q] - s[q];
        else if (t[q] - 1 == e) { out[a] += t[q] - 1 - s[q]; out[b] += 1; }
        else {
            int64_t len = t[q] - s[q];
            if (t[q] == n) { out[a] += 1; len -= 1; }
            out[b] += len;
        }
    }
}

/* Eventual period of the trajectory from N (Brent). Returns -1 past cap. */
static int64_t period1(const int64_t *N, int B, int64_t cap) {
    int64_t tort[MAXB], hare[MAXB], tmp[MAXB];
    memcpy(tort, N, B * sizeof(int64_t));
    step(tort, B, hare);
    int64_t power = 1, lam = 1, steps = 0;
    while (memcmp(tort, hare, B * sizeof(int64_t)) != 0) {
        if (power == lam) { memcpy(tort, hare, B * sizeof(int64_t)); power *= 2; lam = 0; }
        step(hare, B, tmp); memcpy(hare, tmp, B * sizeof(int64_t));
        lam++;
        if (++steps > cap) return -1;
    }
    return lam;
}

void kstep(const int64_t *N, int B, int64_t *out) { step(N, B, out); }

void periods(const int64_t *H, int64_t m, int B, int64_t cap, int64_t *T) {
    for (int64_t r = 0; r < m; r++) T[r] = period1(H + r * B, B, cap);
}

void steps(const int64_t *H, int64_t m, int B, int64_t *out) {
    for (int64_t r = 0; r < m; r++) step(H + r * B, B, out + r * B);
}
