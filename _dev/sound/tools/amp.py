"""An electric guitar amplifier: a clean guitar goes in, two double-tracked takes through a high-gain amp and a 4x12 cabinet come out."""
import numpy as np
from scipy.signal import butter, sosfilt, lfilter, resample_poly


def peq(x, sr, f0, gain_db, q):
    A = 10 ** (gain_db / 40); w = 2 * np.pi * f0 / sr; al = np.sin(w) / (2 * q)
    b = np.array([1 + al * A, -2 * np.cos(w), 1 - al * A]); a = np.array([1 + al / A, -2 * np.cos(w), 1 - al / A])
    return lfilter(b / a[0], a / a[0], x)


def amp(x, sr, drive=1.0, seed=0, bright=0.0):
    """a high-gain amp: tight low end, mid push into two clipping stages, then a closed-back 4x12 cabinet"""
    x = sosfilt(butter(2, 110, 'highpass', fs=sr, output='sos'), x)
    x = peq(x, sr, 850, 9, .7)                                   # the overdrive pedal in front: mids up
    x = sosfilt(butter(1, 5500, fs=sr, output='sos'), x)
    x = x / (np.percentile(np.abs(x), 99.7) + 1e-9)
    up = resample_poly(x, 4, 1)                                  # clip at 4x the rate so it does not alias
    y = np.tanh(3.5 * drive * up + .15) - np.tanh(.15)           # first stage, a little asymmetric
    y = sosfilt(butter(1, 25, 'highpass', fs=4 * sr, output='sos'), y)
    y = sosfilt(butter(1, 9000, fs=4 * sr, output='sos'), y)
    y = np.tanh(3 * drive * y)                                   # second stage
    y = resample_poly(y, 1, 4)
    # tone stack and cabinet
    y = sosfilt(butter(2, 80, 'highpass', fs=sr, output='sos'), y)
    y = peq(y, sr, 110, 3.5, 1.1)                                # cabinet thump
    y = peq(y, sr, 420, -5, 1.0)                                 # a little scoop
    y = peq(y, sr, 2300, 3 + bright, 1.3)                        # presence
    y = peq(y, sr, 3900, -4, 2.5)                                # speaker cone break-up dip
    y = sosfilt(butter(4, 5600, fs=sr, output='sos'), y)         # the speaker's top end
    y = sosfilt(butter(2, 8000, fs=sr, output='sos'), y)
    return y


def warp(x, sr, seed, base_ms=9, depth_ms=4):
    """a second take: the same performance a few milliseconds early or late, drifting slowly"""
    rng = np.random.default_rng(seed); n = len(x)
    k = np.cumsum(rng.standard_normal(n // 512 + 2)); k = (k - k.mean()) / (np.abs(k - k.mean()).max() + 1e-9)
    d = (base_ms + depth_ms * np.interp(np.arange(n) / 512, np.arange(len(k)), k)) * sr / 1000
    return np.interp(np.arange(n) - d, np.arange(n), x, left=0)


def crunch(drive=1.0, bright=0.0):
    """fx for band.py: x stereo -> two takes left and right"""
    def f(x, sr=44100):
        m = x.mean(1); L = amp(warp(m, sr, 1, 0, 2), sr, drive, 1, bright); R = amp(warp(m, sr, 2, 11, 4), sr, drive * 1.08, 2, bright + .8)
        return np.stack([L * .95 + R * .3, R * .95 + L * .3], 1)
    return f
