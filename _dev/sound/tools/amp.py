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


_springs = {}


def spring(sr=44100, seed=0, decay=.55, ms=38, n=9):
    """the impulse response of a spring tank: echoes that each smear into a downward chirp, because the spring carries low notes slower"""
    k = (sr, seed, decay, ms, n)
    if k in _springs: return _springs[k]
    L = int(sr * 2.2); out = np.zeros(L); rng = np.random.default_rng(seed); a = .62; e = np.zeros(L); e[0] = 1
    chirp = e
    for i in range(n):
        for _ in range(26 if i else 14): chirp = lfilter([a, 0, 1], [1, 0, a], chirp)      # stretched all-passes
        d = int(sr * (ms * (i + 1) + rng.uniform(-1.5, 1.5)) / 1000); out[d:] += chirp[:L - d] * decay ** i * (1 if i % 2 else -1)
    out = sosfilt(butter(2, [180, 4600], 'bandpass', fs=sr, output='sos'), out); out /= np.sqrt((out ** 2).sum()); _springs[k] = out
    return out


def surf(bright=8.0, drive=.8, wet=.35, trem=None, decay=.55):
    """fx for band.py: a clean, bright combo amp with a spring reverb; trem=(Hz, depth) is the amp's own tremolo. The loop repeats exactly if
    Hz fits the loop."""
    from scipy.signal import fftconvolve
    def f(x, sr=44100):
        m = sosfilt(butter(2, 95, 'highpass', fs=sr, output='sos'), x.mean(1)); m = peq(m, sr, 2600, bright, .55); m = peq(m, sr, 420, -3, .8)
        m = m / (np.percentile(np.abs(m), 99.5) + 1e-9) * drive; up = resample_poly(m, 4, 1); up = np.tanh(up + .12) - np.tanh(.12)   # the valves round off the pick
        y = resample_poly(up, 1, 4); y = sosfilt(butter(2, 90, 'highpass', fs=sr, output='sos'), y); y = peq(y, sr, 3200, 3, 1.2); y = sosfilt(butter(2, 6800, fs=sr, output='sos'), y)
        if trem: y = y * (1 - trem[1] * (.5 - .5 * np.cos(2 * np.pi * trem[0] * np.arange(len(y)) / sr)))
        w = [fftconvolve(y, spring(sr, s, decay, q))[:len(y)] for s, q in ((1, 37), (2, 43))]
        return np.stack([y + wet * w[0], y + wet * w[1]], 1)
    return f


def bassamp(mix=.5, drive=2.2):
    """fx for band.py: the clean bass plus a driven copy of its middle, so that a phone speaker has something to play"""
    def f(x, sr=44100):
        m = x.mean(1); n = m / (np.percentile(np.abs(m), 99.5) + 1e-9); d = resample_poly(np.tanh(drive * resample_poly(n, 4, 1) + .3), 1, 4)
        d = sosfilt(butter(2, [350, 2600], 'bandpass', fs=sr, output='sos'), d); y = n + mix * d * (np.sqrt((n ** 2).mean()) / (np.sqrt((d ** 2).mean()) + 1e-9)); return np.stack([y, y], 1)
    return f
