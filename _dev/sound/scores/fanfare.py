"""The three jingles, brass and percussion in C, 4/4, 132 bpm. Original material; Muse Sounds.
 finish  (a player crosses the line, over the race music)  a run-up of the trumpets and one bright chord
 win     (the race is over)                                two bars that climb, a cadence
 podium  (a cup is decided)                                four bars with a broad tune, everybody in
One file, audio/music/fanfare.mp3; the places of the three are printed for JINGLES in js/samples.js.
usage: python -E scores/fanfare.py [--encode ../..]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from band import *

# bar: 0-1 finish, 2-4 win, 6-10 podium
CH = ['C', 'C', 'C', 'F G', 'C', 'C', 'C', 'Am F', 'D7 G', 'C', 'C', 'C']
B = Band('fanfare', 132, 12, CH, target=-14, scale={0, 2, 4, 5, 7, 9, 11})
FIN = ["G4:.25' C5:.25' E5:.5' G5:1.5! r:1.5", "r:4"]
WIN = ["G4:.5' C5:.25' D5:.25' E5:.5' C5:.5' G5:1! E5:.5' G5:.5'", "A5:.75 G5:.25' F5:.5' A5:.5' G5:.5' F5:.5' D5:.5' B4:.5'", "C5:.5' E5:.5' G5:2! r:1"]
POD = ["C5:1! G4:.5' C5:.5' E5:1! C5:.5' E5:.5'", "A5:1.5! G5:.25' E5:.25' F5:1 A5:1", "F#5:1 A5:.5' C6:.5' B5:1! G5:.5' B5:.5'", "C6:3! r:1", "r:4"]
tp = B.part('tp', 'muse:tpt', -17, send=.25, width=.5); hn = B.part('hn', 'muse:hn', -21, send=.25, width=.5); tb = B.part('tb', 'muse:tbn', -21, send=.2, width=.5); tu = B.part('tu', 'muse:tba', -24, send=.1, width=.4)
tm = B.part('tm', 'muse:timp', -24, send=.15, width=.4); cy = B.part('cy', 'muse:cym', -25, send=.15, width=.6); sd = B.part('sd', 'muse:sd', -26, send=.1, width=.5)
B.tune(tp, 0, FIN); B.tune(tp, 2, WIN); B.tune(tp, 6, POD)


def hit(t, d, sym, v=104, bass=True):
    """the lower brass under the tune: horns in the middle, trombones below, tuba and timpani on the root"""
    w = voicing(sym, 60, 3); r = B.bass_root(sym, 41)
    hn.add(t, d, w[2], v, ['accent']); hn.add(t, d, w[1], v, ['accent']); tb.add(t, d, w[0] - (12 if w[0] > 58 else 0), v, ['accent']); tb.add(t, d, w[1] - 12, v, ['accent'])
    if bass: tu.add(t, d, r - 12 if r > 45 else r, v); tm.add(t, .5, 48 if r % 12 == 0 else 43 if r % 12 == 7 else 45 if r % 12 == 9 else 41 if r % 12 == 5 else 50, v)


hit(1, 1.5, 'C', 112); cy.add(1, 2, 60, 104)
for t, d, c in ((8, .4, 'C'), (9, .4, 'C'), (10, 1, 'C'), (12, .7, 'F'), (13.5, .4, 'F'), (14, .4, 'G'), (15, .4, 'G'), (16, .4, 'C'), (17, 2, 'C')): hit(t, d, c)
cy.add(17, 2, 60, 104)
for t, d, c in ((24, .9, 'C'), (25.5, .4, 'C'), (26, .9, 'C'), (27, .9, 'C'), (28, 1.4, 'Am'), (30, .9, 'F'), (31, .9, 'F'), (32, .9, 'D7'), (33, .9, 'D7'), (34, .9, 'G'), (35, .9, 'G'), (36, 3, 'C')): hit(t, d, c, 108)
cy.add(24, 2, 60, 96); cy.add(36, 3, 60, 108)
for a, b in ((8, 10), (12, 17), (24, 36)):                                    # a field drum keeps it marching
    t = a
    while t < b: sd.add(t, .2, 60, 96 if t % 1 == 0 else 74); t += .5 if t % 1 == 0 else .25

if __name__ == '__main__':
    main, _ = B.layer(B.main); beat = 60 / 132; out = []; pos = .25; pad = np.zeros((round(.25 * SR), 2)); out.append(pad); P = {}
    main = limit(eq(eq(comp(eq(main, 'highpass', 60), thr=-20, ratio=2, att=.012, rel=.15), 'lowshelf', 250, .7, -2), 'peak', 2500, .7, 1.5), 12)
    for name, a, sec in (('finish', 0, 2.3), ('win', 8, 5.6), ('podium', 24, 8.2)):
        i = round((a * beat) * SR); y = main[i:i + round(sec * SR)].copy(); k = round(.9 * SR); y[-k:] *= (np.cos(np.linspace(0, np.pi / 2, k)) ** 2)[:, None]; y[:200] *= np.linspace(0, 1, 200)[:, None]
        y *= db(-14 - lufs(y)); pk = np.abs(y).max(); y *= min(1, .89 / pk); P[name] = (round(pos, 3), sec); out += [y, pad]; pos += sec + .25
        print(f'{name}: {lufs(y):.1f} LUFS, peak {20 * np.log10(np.abs(y).max()):.1f} dBFS, phone speaker {rms(phone(y)):.1f} dB, brightness ' + ' '.join(f'{v:.0f}' for v in [10 * np.log10((np.abs(np.fft.rfft(y.mean(1))) ** 2)[(f >= lo) & (f < hi)].sum() / (np.abs(np.fft.rfft(y.mean(1))) ** 2).sum()) for f in [np.fft.rfftfreq(len(y), 1 / SR)] for lo, hi in ((20, 300), (300, 1000), (1000, 4000), (4000, 16000))]))
    x = np.concatenate(out); o = os.path.join(B.out, 'fanfare.wav'); sf.write(o, x, SR, subtype='PCM_16'); print('JINGLES', P, 'missing notes', getattr(B, 'miss', 0))
    if '--encode' in sys.argv:
        d = os.path.join(sys.argv[sys.argv.index('--encode') + 1], 'audio', 'music', 'fanfare.mp3'); subprocess.run([FF, '-v', 'error', '-y', '-i', o, '-c:a', 'libmp3lame', '-b:a', '112k', d], check=True); print('wrote', d, os.path.getsize(d) // 1024, 'KB')
