"""Recorded one-shots for the Topsy-Turvy Cup in one small file (audio/fx/topsy.mp3): the fridge door, a mousetrap, the cat, squeaking ducks.
usage: python -E tools/shots.py GAME_DIR        prints the takes for SHOTS in js/samples.js
Each take: layers of (raw/topsy id, start s, length s, level dB, delay ms), fade out s."""
import os, subprocess, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
from hit_scan import load, SR, FF
LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# name -> (filters hp, lp; loudness of the loudest 60 ms in dB, takes)
SETS = {
    'creak': (150, 9000, -20, [([(403527, .22, 1.86, 0, 0)], .3)]),
    'slam': (60, 9000, -12, [([(222763, 4.70, 1.0, 0, 0), (265024, 5.84, .7, -2, 0)], .5), ([(265024, 13.86, .8, 0, 0), (403527, 3.42, .7, -3, 10)], .4)]),
    'trap': (90, 12000, -9, [([(108524, .99, .32, 0, 0), (344741, 2.72, .5, -16, 12)], .2), ([(108524, .99, .32, 0, 0), (344741, 8.14, .5, -14, 12)], .2)]),
    'meow': (200, 9000, -17, [([(110011, .17, 1.05, 0, 0)], .2), ([(412017, .20, 1.0, 0, 0)], .25), ([(146963, .28, .95, 0, 0)], .15)]),
    'squeak': (300, 9000, -16, [([(350917, a, d, 0, 0)], .05) for a, d in ((.08, .24), (1.60, .20), (2.42, .18), (8.36, .22))] + [([(403507, a, d, 0, 0)], .06) for a, d in ((.34, .26), (2.64, .22), (3.86, .28))]),
}
def sources(): return {'fx/topsy.mp3': list(dict.fromkeys(f'topsy/{l[0]}' for v in SETS.values() for t in v[3] for l in t[0]))}
def peak(x): k = int(.06 * SR); return 10 * np.log10(np.convolve(x ** 2, np.ones(k) / k, 'same').max() + 1e-12)
if __name__ == '__main__':
    pad = int(.2 * SR); parts = [np.zeros(pad)]; pos = pad; f = lambda x, h, kind: sosfilt(butter(2, h, kind, fs=SR, output='sos'), x)
    for name, (h, l, lv, takes) in SETS.items():
        cuts = []
        for layers, fo in takes:
            n = int(max(d + w / 1000 for _, _, d, _, w in layers) * SR); y = np.zeros(n)
            for i, a, d, g, w in layers:
                x = load(os.path.join(LAB, 'raw', 'topsy', f'{i}.mp3'))[int(a * SR):int((a + d) * SR)].astype(float); x = f(f(x, h, 'highpass'), l, 'lowpass'); x *= 10 ** ((g - peak(x)) / 20); q = int(w / 1000 * SR); y[q:q + len(x)] += x[:n - q]
            y[:60] *= np.linspace(0, 1, 60); m = int(fo * SR); y[-m:] *= np.cos(np.linspace(0, np.pi / 2, m)) ** 2; y *= 10 ** ((lv - peak(y)) / 20); p = np.abs(y).max()
            if p > .9: y = np.tanh(y / p * 1.6) / np.tanh(1.6) * .9
            cuts.append([round(pos / SR, 3), round(n / SR, 3)]); parts += [y, np.zeros(pad)]; pos += n + pad
        print(f'    {name}: {{ gain: 1, takes: {cuts} }},')
    out = os.path.join(sys.argv[1], 'audio', 'fx', 'topsy.mp3'); sf.write(out + '.wav', np.concatenate(parts).astype(np.float32), SR, subtype='FLOAT')
    subprocess.run([FF, '-v', 'error', '-y', '-i', out + '.wav', '-c:a', 'libmp3lame', '-b:a', '96k', '-ac', '1', out], check=True); os.remove(out + '.wav'); print(os.path.getsize(out) // 1024, 'KB')
