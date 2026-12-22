"""Build the sounds of driving through liquids: audio/fx/liquid-<name>.mp3, one small mono sprite per liquid.

usage: python -E liquids.py GAME_DIR [name,name]     prints the numbers for LIQUIDS in js/samples.js
A sprite holds takes for going `in` and `out`, and what is heard while rolling: `roll` (short smacks, played one by one as the car
moves) or a `loop` (steady spray, stored twice so that the loop points need not be exact).
A take is a list of layers:
  hit(source, start, length, level in dB, delay in ms, rate)              cut from a recording at the start of a sound; rate 0.7: slower and deeper
  wash(source, start, length, level, delay, rate, attack ms, decay ms)    a steady stretch of a recording given a new rise and fall
Look for sounds with hit_scan.py. Sources are raw/liquid/<id>.mp3.
"""
import os, sys, numpy as np
from scipy.signal import butter, sosfiltfilt
from hits import raw, hp, lp, loud, even, mp3, SR
L = 'liquid/'
SPLAT1, SPLAT2, SYRUP, GEL, SQUISH, SLIME, SLIME2 = L + '495118', L + '495117', L + '320041', L + '593990', L + '575333', L + '848946', L + '433840'
POPS, HONEY, STICKY, MUD, SWAB = L + '325582', L + '764992', L + '832473', L + '207142', L + '521948'
SPLASH, CAR, PUDDLE, STEP, STREAM, DROPS, DRIPS, ROAD, PLASH = L + '390391', L + '563021', L + '841834', L + '249930', L + '637948', L + '543649', L + '155457', L + '613963', L + '398039'
def hit(src, t, d, db=0, ms=0, rate=1): return ('hit', src, t, d, db, ms, rate)
def wash(src, t, d, db=0, ms=0, rate=1, att=8, dec=120): return ('wash', src, t, d, db, ms, rate, att, dec)

# hp / lp: filters in Hz (a phone plays nothing much below 300); soften: dB by which sharp ticks are rounded off
SETS = {
    # thick and wet: a slap into it with a gel squelch right behind; smacks of single tyres; a pop as they pull free
    'jam': dict(hp=220, lp=7000,
        **{'in': dict(soften=3, takes=[
            [hit(SYRUP, 20.07, .30), hit(GEL, 6.63, .16, -3, 45, .85), hit(SQUISH, 5.60, .10, -8, 190, .8)],
            [hit(SYRUP, 33.98, .28), hit(GEL, 8.85, .17, -3, 35, .8), hit(HONEY, 6.23, .12, -7, 200, .9)],
            [hit(SPLAT1, .07, .26), hit(GEL, 24.86, .15, -2, 50, .8), hit(SQUISH, 3.66, .17, -7, 130, .75)]]),
           'roll': dict(soften=4, takes=[
            [hit(HONEY, 25.73, .10), hit(STICKY, 29.16, .09, -4, 18)], [hit(MUD, 2.70, .11), hit(HONEY, 9.78, .07, -5, 30)],
            [hit(STICKY, 11.41, .12), hit(HONEY, 22.21, .07, -3, 8)], [hit(SYRUP, 14.73, .09), hit(GEL, 27.69, .10, -5, 30, .9)],
            [hit(MUD, 7.73, .08), hit(STICKY, 45.90, .10, -2, 20)], [hit(HONEY, 11.36, .08), hit(GEL, 14.99, .10, -4, 24, .85)],
            [hit(SYRUP, 11.80, .09), hit(STICKY, 29.43, .09, -3, 22)], [hit(SWAB, .41, .10, 0, 0, .8), hit(HONEY, 8.05, .06, -4, 12)]]),
           'out': dict(soften=3, takes=[
            [hit(STICKY, 29.05, .10, -7), hit(POPS, 1.82, .09, 0, 70), hit(HONEY, 25.73, .09, -9, 180)],
            [hit(STICKY, 11.33, .10, -7), hit(POPS, .25, .09, 0, 62, 1.1), hit(MUD, 5.57, .08, -9, 165)],
            [hit(GEL, 24.86, .09, -8, 0, .9), hit(POPS, 3.55, .09, 0, 75, .93), hit(HONEY, 14.64, .06, -8, 190)]])}),
    # the same, slower, deeper and stretchier, and less of it: slowed-down recordings, no top end
    'honey': dict(hp=170, lp=2600,
        **{'in': dict(soften=3, takes=[
            [hit(SYRUP, 12.70, .30, 0, 0, .62), hit(SQUISH, 25.14, .24, -4, 90, .5)],
            [hit(SYRUP, 7.42, .30, 0, 0, .66), hit(SQUISH, 4.68, .20, -4, 80, .45)],
            [hit(SPLAT2, .03, .26, 0, 0, .6), hit(SLIME, 9.08, .24, -4, 100, .5)]]),
           'roll': dict(soften=4, takes=[
            [hit(SQUISH, 23.59, .20, 0, 0, .5)], [hit(GEL, 8.85, .14, 0, 0, .42)], [hit(SLIME, 14.62, .20, 0, 0, .5)],
            [hit(SQUISH, 2.42, .19, 0, 0, .45)], [hit(SLIME2, .14, .18, 0, 0, .48)]]),
           'out': dict(soften=3, takes=[
            [hit(SLIME, 9.08, .20, -6, 0, .6), hit(POPS, 7.71, .10, 0, 230, .62), hit(HONEY, 9.78, .08, -8, 400, .6)],
            [hit(SQUISH, 21.24, .13, -6, 0, .5), hit(POPS, 9.25, .10, 0, 200, .66), hit(HONEY, 19.48, .08, -8, 380, .62)],
            [hit(SLIME, 12.36, .22, -6, 0, .65), hit(POPS, 11.00, .10, 0, 240, .58)]])}),
    # thin and light: small splashes, a soft spray, drips
    'milk': dict(hp=350, lp=6500,
        **{'in': dict(soften=2, takes=[[hit(SPLASH, 8.24, .42), hit(PLASH, .10, .22, -8, 60)], [hit(SPLASH, 15.60, .38), hit(PUDDLE, .0, .10, -4, 0, .8)], [hit(SPLASH, 2.62, .36), hit(PLASH, .13, .24, -3)]]),
           'out': dict(soften=5, takes=[
            [hit(DRIPS, 9.58, .09), hit(DROPS, 6.11, .08, -2, 120), hit(DRIPS, 18.83, .09, -5, 290)],
            [hit(DROPS, 6.85, .10), hit(DRIPS, 28.35, .09, -1, 95), hit(DROPS, 2.34, .08, -6, 250)],
            [hit(DRIPS, 35.66, .10), hit(DRIPS, 2.12, .08, -3, 150), hit(DROPS, 6.11, .08, -6, 240, 1.15)]])},
        loop=dict(base=(STREAM, 1.65, 1.2), over=(CAR, 1.0, -4), xf=.15, hp=750, lp=7500)),
    # a shallow puddle on asphalt: over in a moment, so a quick, bright burst; then the wet tyres hiss for a moment on the road
    'water': dict(hp=700, lp=13000,
        **{'in': dict(soften=3, takes=[
            [wash(CAR, .80, .42, 0, 0, 1.1, 5, 75), hit(STEP, 2.49, .10, -3), hit(PUDDLE, 0, .16, -3, 25, 1.1)],
            [wash(CAR, 1.15, .42, 0, 0, 1.15, 9, 85), hit(STEP, 1.79, .10, -2), hit(SPLASH, 8.24, .25, -5, 20, 1.25)],
            [wash(CAR, 1.55, .42, 0, 0, 1.05, 4, 70), hit(PUDDLE, 0, .14, -1, 0, 1.2), hit(STEP, 2.13, .12, -4, 45)]]),
           'out': dict(soften=1, takes=[
            [wash(CAR, 1.9, .60, 0, 0, 1.1, 25, 150), hit(DROPS, 5.56, .07, -12, 190)],
            [wash(ROAD, 13.1, .60, 0, 0, 1.35, 25, 140), wash(CAR, 2.2, .55, -2, 0, 1.2, 25, 160)]])},
        loop=dict(base=(CAR, .75, 1.3), over=(ROAD, 13.0, -9), xf=.15, hp=1100, lp=13000)),
}

def layer(l):
    kind, src, t, d, db, ms, rate = l[:7]; x = raw(src); a = max(0, int(t * SR))
    if kind == 'hit':  # from the first moment within 26 dB of the peak near t
        a = max(0, a - int(.012 * SR)); e = np.abs(x[a:a + int(.05 * SR)]); a = max(0, a + int(np.flatnonzero(e > e.max() * .05)[0]) - 40)
    y = x[a:a + int(d * SR)].copy()
    if rate != 1: y = np.interp(np.arange(0, len(y) - 1, rate), np.arange(len(y)), lp(y, min(20000, SR * .45 * min(1, 1 / rate)), 4))
    if kind == 'wash':
        e = np.sqrt(sosfiltfilt(butter(1, 6, fs=SR, output='sos'), y ** 2).clip(1e-10)); k = np.arange(len(y)) / SR * 1000
        y = y / e * np.minimum(1, k / l[7]) * np.exp(-np.maximum(0, k - l[7]) / l[8]); n = int(len(y) * .3)
    else: y[:60] *= np.linspace(0, 1, 60); n = int(len(y) * .45)
    y[-n:] *= np.cos(np.linspace(0, np.pi / 2, n)) ** 2
    return np.concatenate([np.zeros(int(ms / 1000 * SR)), y * 10 ** ((db - loud(y)) / 20)])
def take(tk, S):
    P = [layer(l) for l in tk]; y = np.zeros(max(map(len, P)))
    for q in P: y[:len(q)] += q
    return lp(hp(y, S['hp']), S['lp'])
def flat(y): return y / np.sqrt(sosfiltfilt(butter(1, 5, fs=SR, output='sos'), y ** 2).clip(1e-9)) * .1
def loop(D):
    (src, a, d), (src2, a2, db) = D['base'], D['over']; n = int(D['xf'] * SR); f = lambda x: lp(hp(x, D['hp'], 4), D['lp'])
    y = flat(f(raw(src))[int(a * SR):int((a + d) * SR)]); z = flat(f(raw(src2))[int(a2 * SR):int(a2 * SR) + len(y)]); y = y[:len(z)]
    y = flat(y + z * 10 ** (db / 20)); m = len(y) - n; w = np.sin(np.linspace(0, np.pi / 2, n)); o = y[:m].copy(); o[:n] = y[:n] * w + y[m:] * w[::-1]
    return o
def sources():
    """raw ids per file, for credits.py"""
    return {f'fx/liquid-{k}.mp3': list(dict.fromkeys([l[1] for p in ('in', 'roll', 'out') if p in S for tk in S[p]['takes'] for l in tk] + ([S['loop']['base'][0], S['loop']['over'][0]] if 'loop' in S else []))) for k, S in SETS.items()}

if __name__ == '__main__':
    game = sys.argv[1]; only = sys.argv[2].split(',') if len(sys.argv) > 2 else SETS
    for k in only:
        S = SETS[k]; T = {}
        # every take of a phase equally loud (loudness while it sounds: energy over its length would favour short ones)
        for p in ('in', 'roll', 'out'):
            if p not in S: continue
            ys = [take(tk, S) for tk in S[p]['takes']]; q = 10 ** (-S[p].get('soften', 0) / 20)
            for i in range(4): ys = [even(y, q if i < 3 else 1) for y in ys]
            m = max(np.abs(y).max() for y in ys); T[p] = [y * .8 / m for y in ys]
        pos = .1; out = [np.zeros(int(.1 * SR))]; print(f"    {k}: {{ src: 'fx/liquid-{k}.mp3',")
        for p, ys in T.items():
            cuts = []
            for y in ys: cuts.append(f'[{pos:.3f}, {len(y) / SR:.3f}]'); g = int(.09 * SR); out += [y, np.zeros(g)]; pos += (len(y) + g) / SR
            print(f"      {p}: [{', '.join(cuts)}],   // loud {loud(ys[0]):.1f}")
        if 'loop' in S:
            o = loop(S['loop']); o *= .5 / np.abs(o).max(); rms = 20 * np.log10(np.sqrt((hp(o, 200) ** 2).mean())); out += [o, o]
            e = np.sqrt((np.tile(o, 2)[:len(o) * 2 // 2400 * 2400].reshape(-1, 2400) ** 2).mean(1)); print(f"      loop: [{pos:.3f}, {len(o) / SR:.4f}],   // rms {rms:.1f} dB, swing {20 * np.log10(e.max() / e.min()):.1f} dB")
        print('    },'); mp3(np.concatenate(out), os.path.join(game, f'audio/fx/liquid-{k}.mp3'), 96)
