"""Continuous Morlet wavelet transform, the standard method of Torrence and Compo (1998), computed via FFT.

Used by the chapter to compare wavelets with the Goertzel spectrum of the Cycle Scanner.
Torrence, C., and G. P. Compo (1998): "A Practical Guide to Wavelet Analysis", Bulletin of the American
Meteorological Society 79(1), 61-78.
"""
import math
import numpy as np

W0 = 6.0                                                    # the usual Morlet wavelet
FOURIER = 4 * math.pi / (W0 + math.sqrt(2 + W0 ** 2))       # cycle length = FOURIER * scale


def cwt(x, lengths):
    """Complex wavelet coefficients, one row per cycle length, one column per bar.

    Both ends are padded by point reflection, which keeps level and slope continuous: the kindest padding
    for trending prices. At a bar t, abs(W) is the size of the cycle and angle(W) its phase: the cycle
    behaves like cos(angle(W)) there.
    """
    x = np.asarray(x, float)
    n = len(x)
    left = 2 * x[0] - x[1:n][::-1]
    right = 2 * x[-1] - x[:-1][::-1]
    xp = np.concatenate([left, x, right])
    xp = xp - xp.mean()
    omega = 2 * np.pi * np.fft.fftfreq(len(xp))
    spectrum = np.fft.fft(xp)
    out = np.empty((len(lengths), n), complex)
    for i, length in enumerate(lengths):
        s = length / FOURIER
        psi = np.pi ** -0.25 * np.sqrt(2 * np.pi * s) * np.exp(-0.5 * (s * omega - W0) ** 2) * (omega > 0)
        out[i] = np.fft.ifft(spectrum * psi)[len(left):len(left) + n]
    return out
