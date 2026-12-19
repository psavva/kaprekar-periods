"""ctypes wrapper for kstep.c (build: cc -O2 -shared -fPIC -o libkstep.so kstep.c)."""
import ctypes, os
import numpy as np
_lib = ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'libkstep.so'))
_p = np.ctypeslib.ndpointer(dtype=np.int64, flags='C_CONTIGUOUS')
_lib.kstep.argtypes = [_p, ctypes.c_int, _p]
_lib.periods.argtypes = [_p, ctypes.c_int64, ctypes.c_int, ctypes.c_int64, _p]


def step(N):
    N = np.ascontiguousarray(N, dtype=np.int64); out = np.empty_like(N)
    _lib.kstep(N, len(N), out); return out


def periods(H, cap=100000):
    H = np.ascontiguousarray(H, dtype=np.int64); T = np.empty(len(H), dtype=np.int64)
    _lib.periods(H, len(H), H.shape[1], cap, T); return T


_lib.steps.argtypes = [_p, ctypes.c_int64, ctypes.c_int, _p]


def steps(H):
    """One Kaprekar step applied to every row of a histogram array."""
    H = np.ascontiguousarray(H, dtype=np.int64); out = np.empty_like(H)
    _lib.steps(H, len(H), H.shape[1], out); return out
