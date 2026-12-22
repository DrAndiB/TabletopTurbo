"""Hold a wandering engine recording at one pitch, so that a loop cut from it does not wobble.

usage: python -E flat_pitch.py IN OUT.wav --from S --to S [--lo 60] [--hi 1500] [--smooth 0.25]
Follows how the whole pattern of harmonics slides up and down (log-frequency spectra matched against their neighbours
and against the average), then resamples the stretch by the inverse. Prints the wander before and after, in cents.
"""
import argparse, os, subprocess, numpy as np, soundfile as sf
from scipy.ndimage import gaussian_filter1d
from scipy.signal import butter, sosfiltfilt

FF = os.environ.get('FFMPEG', 'ffmpeg'); SR = 44100
ap = argparse.ArgumentParser()
ap.add_argument('inp'); ap.add_argument('out')
ap.add_argument('--from', dest='a', type=float, required=True); ap.add_argument('--to', dest='b', type=float, required=True)
ap.add_argument('--lo', type=float, default=60); ap.add_argument('--hi', type=float, default=1500)
ap.add_argument('--smooth', type=float, default=0.25, help='seconds; the wander is followed no faster than this')
ap.add_argument('--passes', type=int, default=3)

WIN, HOP, PAD, CT = 0.24, 0.03, 4, 4.0  # window and step in s, zero padding, resolution in cents


def track(x, lo, hi, smooth):
    """Pitch of each frame against the average of all frames, in cents."""
    n, h = int(WIN * SR), int(HOP * SR)
    f = np.fft.rfftfreq(n * PAD, 1 / SR); g = lo * 2 ** (np.arange(0, 1200 * np.log2(hi / lo), CT) / 1200)
    S = []
    for i in range(0, len(x) - n, h):
        s = np.interp(g, f, np.log(np.abs(np.fft.rfft(x[i:i + n] * np.hanning(n), n * PAD)) + 1e-6))
        S.append(s - gaussian_filter1d(s, 150 / CT))  # the lines without the overall colour
    S = np.array(S); m = int(260 / CT); c = np.zeros(len(S))
    ref = S[len(S) // 2]
    for _ in range(4):
        for k, s in enumerate(S):
            r = np.array([np.dot(s[m + d:len(s) - m + d], ref[m:-m]) for d in range(-m, m + 1)])
            j = int(np.clip(r.argmax(), 1, 2 * m - 1)); a, b, d = r[j - 1:j + 2]
            c[k] = (j - m + .5 * (a - d) / (a - 2 * b + d - 1e-12)) * CT
        # the reference for the next round: all frames moved to the same pitch and averaged
        ref = np.mean([np.interp(np.arange(len(g)) + v / CT, np.arange(len(g)), s) for s, v in zip(S, c)], 0)
    c -= np.median(c)
    t = (np.arange(len(c)) * h + n / 2) / SR
    return t, gaussian_filter1d(np.convolve(np.pad(c, 2, 'edge'), np.ones(5) / 5, 'valid'), smooth / HOP / 2.5)


def main():
    o = ap.parse_args()
    raw = subprocess.run([FF, '-v', 'error', '-i', o.inp, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(np.float64)
    x = sosfiltfilt(butter(2, 25, 'highpass', fs=SR, output='sos'), x)[int(o.a * SR):int(o.b * SR)]
    for p in range(o.passes):
        t, c = track(x, o.lo, o.hi, o.smooth)
        print(f'pass {p}: wander {c.max() - c.min():.0f} cents, std {c.std():.1f}')
        rate = 2 ** (-np.interp(np.arange(len(x)) / SR, t, c) / 1200)  # read slower where the engine is sharp
        pos = np.concatenate([[0], np.cumsum(rate)])[:-1]; pos = pos[pos < len(x) - 2]
        k = pos.astype(int); u = pos - k; q = np.pad(x, (1, 3)); a, b, d, e = q[k], q[k + 1], q[k + 2], q[k + 3]
        x = b + .5 * u * (d - a + u * (2 * a - 5 * b + 4 * d - e + u * (3 * (b - d) + e - a)))
    t, c = track(x, o.lo, o.hi, o.smooth); print(f'after: wander {c.max() - c.min():.0f} cents, std {c.std():.1f}  ({len(x) / SR:.2f} s)')
    sf.write(o.out, x / np.abs(x).max() * .9, SR, subtype='PCM_16')


if __name__ == '__main__': main()
