"""Build the recorded hits: audio/fx/hits.mp3 (one sprite, mono) and audio/fx/skid-<name>.mp3 (doubled loops).

usage: python -E hits.py GAME_DIR        prints the numbers for HITS and SKIDS in js/samples.js
Each take is (source, start of the hit in s, length in s), or a list of such layers with a level in dB and a delay in ms.
A source is raw/<source>.mp3 (or .wav, .m4a, .flac), e.g. 'hits/553899' or 'own/ceramic'. Find hits with hit_scan.py.
"""
import json, os, subprocess, sys, glob, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, sosfiltfilt
from hit_scan import load, env, SR, FF
LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MUG, CER, JAR, TAP, TIN, CAN = 'hits/553899', 'hits/610269', 'hits/406353', 'hits/855308', 'hits/624490', 'hits/500029'
FRUIT, MELON, CHALK, BIT, OBJ, BOX = 'hits/392587', 'hits/369881', 'hits/275217', 'hits/505963', 'hits/505964', 'hits/412864'
WBOX, WBLK, BRICK, ROCK, TOY, LEGO, CARD, BALL, POOL = 'hits/640602', 'hits/475273', 'hits/391765', 'hits/179365', 'hits/657830', 'hits/518946', 'hits/625306', 'hits/869172', 'hits/62331'
def clack(a, b): return [(BIT, a, 0.09, 0, 0), (BOX, b, 0.2, -9, 6)]     # a plastic knock, and loose wheels and axles rattling
def touch(a, b): return [(OBJ, a, 0.14, 0, 0), (BOX, b, 0.2, -13, 14)]   # the body on wood, then the wheels
def slab(a, r, b): return [(BIT, a, 0.09, 0, 0), (ROCK, r, 0.2, -3, 2), (BOX, b, 0.2, -12, 14)]   # the body on stone or tile, then the wheels
def plop(a, b): return [(FRUIT, a, 0.15, 0, 0), (BOX, b, 0.2, -15, 16)]   # onto cloth, sand or grass
def brick(a, r): return [(BRICK, a, 0.16, 0, 0), (ROCK, r, 0.2, -3, 0)]
# hp / lp: filters in Hz (a phone plays nothing much below 200)
SETS = {
    'ceramic': dict(soften=1, hp=250, soft=[(MUG, 3.333, .28), (MUG, 5.486, .25), (MUG, 9.179, .22), (MUG, 13.63, .28)],
                    hard=[(CER, 4.208, .30), (CER, 9.098, .30), (CER, 16.939, .30), (CER, 23.298, .28)]),
    'glass': dict(soften=3.5, hp=250, soft=[(TAP, .533, .24), (TAP, 1.537, .24), (TAP, 2.533, .24), (TAP, 3.539, .22)],
                  hard=[(JAR, 1.003, .21), (JAR, 2.007, .21), (JAR, 3.230, .22), (JAR, 4.007, .21)]),
    'metal': dict(soften=1.5, hp=250, soft=[(TIN, .112, .24), (TIN, 5.207, .22), (TIN, 11.151, .24), (TIN, 14.151, .17)],
                  hard=[(CAN, .841, .32), (CAN, 1.770, .26), (CAN, 4.155, .28), (CAN, 5.958, .30)]),
    'soft': dict(soften=3, hp=190, lp=4500, soft=[(FRUIT, .671, .16), (FRUIT, 2.286, .14), (FRUIT, 3.885, .14)],
                 hard=[(MELON, 1.957, .18), (MELON, 6.588, .18), (MELON, 16.78, .18), (MELON, 18.925, .18)]),
    'sugar': dict(soften=9, hp=700, soft=[(CHALK, 20.12, .10), (CHALK, 22.075, .12), (CHALK, 24.449, .10), (CHALK, 29.728, .12)],
                  hard=[(CHALK, 9.106, .12), (CHALK, 14.923, .12), (CHALK, 17.276, .14), (CHALK, 26.849, .14)]),
    'car': dict(soften=3, hp=250, soft=[clack(7.402, 2.275), clack(9.272, 6.776), clack(12.9, 7.645), clack(14.665, 9.989)]),
    'landWood': dict(soften=1, hp=200, lp=5000, soft=[touch(2.314, 6.776), touch(7.602, 2.275), touch(11.414, 7.645), touch(14.792, 2.516)]),
    'wood': dict(soften=2, hp=220, soft=[(WBOX, 2.728, .20), (WBOX, 7.117, .20), (WBOX, 11.796, .20), (WBOX, 15.710, .20)],
                 hard=[(WBLK, 10.225, .20), (WBLK, 12.130, .19), (WBLK, 16.129, .20), (WBOX, 17.869, .20)]),
    'stone': dict(soften=3, hp=220, soft=[(BRICK, 21.896, .18), (BRICK, 22.739, .18), (BRICK, 23.285, .18), (BRICK, 23.756, .15)],
                  hard=[brick(1.148, 5.973), brick(3.669, 4.778), brick(8.800, 6.250), brick(11.311, 8.386)]),
    'plastic': dict(soften=2.5, hp=250, soft=[(TOY, 1.172, .12), (LEGO, 3.270, .18), (TOY, 6.867, .16), (LEGO, 8.147, .16)],
                    hard=[(LEGO, .128, .16), (LEGO, 1.091, .17), (LEGO, 2.225, .16), (LEGO, 7.590, .22)]),
    'paper': dict(soften=2, hp=200, lp=5000, soft=[(CARD, 10.456, .18), (CARD, 10.907, .18), (CARD, 11.178, .18), (CARD, 11.640, .18)],
                  hard=[(CARD, 2.245, .20), (CARD, 3.896, .20), (CARD, 5.694, .20), (CARD, 6.009, .20)]),
    'rubber': dict(soften=2, hp=220, lp=4000, soft=[(BALL, 7.353, .18), (BALL, 7.616, .18), (BALL, 7.843, .16), (BALL, 8.039, .15)],
                   hard=[(BALL, .141, .20), (BALL, 1.385, .20), (BALL, 5.779, .20), (BALL, 6.690, .20)]),
    'ball': dict(soften=6, hp=500, soft=[(POOL, 8.142, .10), (POOL, 14.243, .10), (POOL, 14.384, .11), (POOL, 16.584, .10)],
                 hard=[(POOL, 13.515, .12), (POOL, 16.241, .10), (POOL, 19.148, .10), (POOL, 27.597, .12)]),
    'landStone': dict(soften=2, hp=220, lp=6500, soft=[slab(7.402, 5.973, 6.776), slab(9.272, 6.250, 2.275), slab(12.9, 4.778, 7.645), slab(14.665, 8.386, 2.516)]),
    'landSoft': dict(soften=2, hp=180, lp=2800, soft=[plop(.671, 6.776), plop(2.286, 2.275), plop(3.885, 7.645), plop(.671, 2.516)]),
}
# Skids: steady stretches of `base` joined by crossfades, `over` on top (level in dB), filters in Hz
SKIDS = {
    'wood': dict(base=('hits/235493', [(2.85, 1.05), (4.62, 0.85)]), over=('hits/844745', 14.0, -7), xf=0.12, lp=7000),        # a toy car pushed over a wooden floor, rubber on wood with a little cloth
    'smooth': dict(base=('hits/235493', [(2.85, 1.05), (4.62, 0.85)]), over=('hits/844745', 14.0, 1), xf=0.12, hp=450, lp=8000),  # tile, glass, plastic: less rumble, more rubber
    'sand': dict(base=('hits/576088', [(0.5, 1.6)]), over=('hits/438684', 22.0, -3), xf=0.15, lp=4500),                        # sand rubbed, and small stones rolling
    'cloth': dict(base=('hits/679975', [(0.5, 1.6)]), over=('hits/512287', 4.95, -2), xf=0.15, lp=4500),                       # a carpet scraped, a cloth rubbed
}

def sources():
    """raw ids per file, for credits.py"""
    ids = []
    for s in SETS.values():
        for tk in s['soft'] + s.get('hard', []):
            for l in (tk if isinstance(tk, list) else [tk]): ids.append(l[0])
    return {'fx/hits.mp3': list(dict.fromkeys(ids)), **{f'fx/skid-{k}.mp3': [d['base'][0], d['over'][0]] for k, d in SKIDS.items()}}

_c = {}
def raw(name):
    if name not in _c: _c[name] = load(next(p for p in glob.glob(os.path.join(LAB, 'raw', name + '.*')) if not p.endswith('.json')))
    return _c[name]
def hp(x, f, n=2): return sosfilt(butter(n, f, 'highpass', fs=SR, output='sos'), x)
def lp(x, f, n=2): return sosfilt(butter(n, f, 'lowpass', fs=SR, output='sos'), x)
def loud(x):
    """energy (dB) weighted roughly as the ear does: 200 Hz high-pass and +4 dB above 1.5 kHz"""
    y = hp(x, 200); y = y + 0.58 * hp(y, 1500, 1); return 10 * np.log10((y ** 2).sum() / SR + 1e-12)
def cut(src, t, d):
    """d seconds from the very start of the hit near t: the first moment within 26 dB of its peak"""
    x = raw(src); a = max(0, int((t - .012) * SR)); s = x[a:a + int(.04 * SR)]; e = np.abs(s)
    a += int(np.flatnonzero(e > e.max() * 0.05)[0]); a = max(0, a - 40)
    y = x[a:a + int(d * SR)].copy(); y[:30] *= np.linspace(0, 1, 30); n = int(len(y) * .45); y[-n:] *= np.cos(np.linspace(0, np.pi / 2, n)) ** 2
    return y
def take(tk, s):
    L = tk if isinstance(tk, list) else [(*tk, 0, 0)]; parts = []
    for src, t, d, db, ms in L:
        y = cut(src, t, d); y = y * 10 ** ((db - loud(y)) / 20); parts.append(np.concatenate([np.zeros(int(ms / 1000 * SR)), y]))
    y = np.zeros(max(map(len, parts)))
    for q in parts: y[:len(q)] += q
    y = hp(y, s['hp'])
    if 'lp' in s: y = lp(y, s['lp'])
    return y
def even(y, q):
    if q < 1: c = np.abs(y).max() * q ** (1 / 3); y = np.tanh(y / c * 1.2) * c / 1.2
    return y * 10 ** (-loud(y) / 20)
def mp3(x, out, kbps):
    os.makedirs(os.path.dirname(out), exist_ok=True); tmp = out + '.tmp.wav'; sf.write(tmp, x.astype(np.float32), SR, subtype='FLOAT')
    subprocess.run([FF, '-v', 'error', '-y', '-i', tmp, '-map_metadata', '-1', '-c:a', 'libmp3lame', '-b:a', f'{kbps}k', '-ac', '1', out], check=True); os.remove(tmp)
    print(f'{out}: {os.path.getsize(out) / 1024:.0f} KB, {len(x) / SR:.2f} s')

if __name__ == '__main__':
    game = sys.argv[1]; pos = .2; out = [np.zeros(int(.2 * SR))]; print('sets: {')
    for k, s in SETS.items():
        line = f'  {k}: {{'; T = {t: [take(x, s) for x in s[t]] for t in ('soft', 'hard') if t in s}
        # every take equally loud, soft or hard (the impact strength sets the level in the game), sharp clicks rounded off
        # by `soften` dB so that a short tick can be as loud as a thud without a tall peak; as hot as the sharpest allows
        q = 10 ** (-s.get('soften', 0) / 20)
        for _ in range(4): T = {t: [even(y, q if _ < 3 else 1) for y in ys] for t, ys in T.items()}
        m = max(np.abs(y).max() for ys in T.values() for y in ys); T = {t: [y * .8 / m for y in ys] for t, ys in T.items()}
        for t, ys in T.items():
            cuts = []
            for y in ys:
                cuts.append(f'[{pos:.3f}, {len(y) / SR:.3f}]'); g = int(.11 * SR); out += [y, np.zeros(g)]; pos += (len(y) + g) / SR
            line += f' {t}: [{", ".join(cuts)}],'; line += f' /* loud {loud(ys[0]):.1f} */'
        print(line, '},')
    mp3(np.concatenate(out), os.path.join(game, 'audio/fx/hits.mp3'), 96)
    # skids: the stretches joined by equal-power crossfades, level ridden flat, seam crossfaded, stored twice
    def flat(y): e = np.sqrt(sosfiltfilt(butter(1, 5, fs=SR, output='sos'), y ** 2).clip(1e-9)); return y / e * .1
    for name, S in SKIDS.items():
        n = int(S['xf'] * SR); fi = np.sin(np.linspace(0, np.pi / 2, n)); fo = fi[::-1]; low = S.get('hp', 250); x = hp(raw(S['base'][0]), low, 4)
        segs = [flat(x[int(a * SR):int((a + d) * SR)]) for a, d in S['base'][1]]; y = segs[0]
        for q in segs[1:]: y = np.concatenate([y[:-n], y[-n:] * fo + q[:n] * fi, q[n:]])
        r, a, db = S['over']; z = hp(raw(r), low, 4)[int(a * SR):int(a * SR) + len(y)]
        if len(z) < len(y): z = np.tile(z, 3)[:len(y)]
        y = flat(y + flat(z) * 10 ** (db / 20)); L = len(y) - n; loop = y[:L].copy(); loop[:n] = y[:n] * fi + y[L:] * fo
        e = env(np.tile(loop, 2), 50); print(f"skid {name}: loop {L / SR:.6f} s, level swing {20 * np.log10(e[SR//5:-SR//5].max() / e[SR//5:-SR//5].min()):.1f} dB")
        loop = lp(np.tile(loop, 3), S['lp'])[L:]  # (filter settled) two copies
        mp3(loop * .5 / np.abs(loop).max(), os.path.join(game, f'audio/fx/skid-{name}.mp3'), 96)
