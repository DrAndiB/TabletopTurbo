"""The volcano: a B-movie disaster in D minor, 4/4, 162 bpm, 40 bars (59.259259 s). Original material.
A real pipe organ (VCSL, CC0) screams the tune over galloping guitars (MuseScore's guitar through tools/amp.py), bass and a
Muse Sounds drum kit. A B A C A. Final lap: violins, horns and timpani run for their lives."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from band import *
from amp import crunch

Ac, Bc, Cc = ['Dm', 'Dm', 'Bb', 'A', 'Dm', 'Dm', 'Gm A', 'Dm'], 'Gm Dm Bb A Gm Dm E A7'.split(), 'Bb C Dm Dm Bb C A A7'.split()
B = Band('volcano', 162, 40, Ac + Bc + Ac + Cc + Ac, target=-15.9, scale={2, 4, 5, 7, 9, 10, 0, 1, 8}); B.flats = True
A = ["D5:.5 D5:.5 F5:.5 D5:.5 A5:1 G#5:.5 A5:.5", "F5:.5 D5:.5 F5:.5 E5:.5 D5:1 r:1", "D5:.5 D5:.5 F5:.5 D5:.5 Bb4:1 D5:.5 F5:.5", "E5:.5 C#5:.5 E5:.5 G5:.5 C#5:1 A4:1", "D5:.5 D5:.5 F5:.5 D5:.5 A5:1 G#5:.5 A5:.5", "A5:.5 F5:.5 D5:.5 F5:.5 A4:1 D5:1", "Bb4:.5 D5:.5 G5:.5 F5:.5 E5:.5 C#5:.5 A4:.5 C#5:.5", "D5:1 A4:.5 F5:.5 D5:1 r:1"]
T = ["G5:2 Bb4:1 D5:1", "F5:2 A4:1 D5:1", "D5:1.5 F5:.5 D5:1 Bb4:1", "C#5:1 E5:1 A5:1.5 r:.5", "G5:1.5 A5:.5 G5:1 D5:1", "F5:1.5 G5:.5 F5:1 D5:1", "E5:1 G#5:1 B4:1 E5:1", "G5:1 E5:1 C#5:1 A4:1"]
C = ["F5:.5 r:.5 F5:.5 D5:.5 Bb4:1 D5:1", "G5:.5 r:.5 G5:.5 E5:.5 C5:1 E5:1", "A5:.5 r:.5 A5:.5 F5:.5 D5:1 F5:1", "E5:.5 F5:.5 E5:.5 D5:.5 A4:1 r:1", "D5:.5 r:.5 D5:.5 F5:.5 Bb4:1 F5:1", "E5:.5 r:.5 E5:.5 G5:.5 C5:1 G5:1", "C#5:.5 E5:.5 G5:.5 E5:.5 A5:1 E5:1", "G5:.5 E5:.5 C#5:.5 A4:.5 C#5:.5 E5:.5 G5:1"]
lead = B.part('lead', 'vcsl:Renaissance Organ|8foot', -18.5, send=.25, width=.4); top = B.part('top', 'vcsl:Renaissance Organ|4foot', -23, send=.25, width=.4); pad = B.part('pad', 'vcsl:Renaissance Organ|8foot', -26, send=.2, width=.6)
gtr = B.part('gtr', 'basic:egtr:clean', -22, send=.05, fx=crunch(1.0)); bass = B.part('bass', 'basic:ebass', -21.5, send=.02, width=.3); kit = B.part('kit', 'muse:kit', -20, send=.06, width=.6)
B.tune((lead, top), 0, A + T + A + C + A, legato=.9); B.pad(pad, 60, 3, 80)
for t, d, sym in B.chords:
    r = B.bass_root(sym, 38); p = r + 12 if r < 40 else r
    for i in range(int(d)):
        for o, l, v in ((0, .45, 100), (.5, .2, 84), (.75, .2, 88)):
            bass.add(t + i + o, l, r, v)
            if not 8 <= t / 4 < 16:
                for q in (p, p + 7): gtr.add(t + i + o, l, q, v)
    if 8 <= t / 4 < 16:
        for q in (p, p + 7, p + 12): gtr.add(t, d * .95, q, 96)
B.drums(kit, range(40), kick='x..xx..xx..xx..x', snare='....x.......x...', hat='x.x.x.x.x.x.x.x.'); B.drums(kit, [7, 15, 23, 31, 39], snare='........x.x..xxx'); B.drums(kit, [0, 8, 16, 24, 32], crash='x...............'); B.drums(kit, range(8, 16), ride='x...x...x...x...')
vn = B.part('vn', 'muse:vn1', -21, final=True, send=.12, width=.4); hn = B.part('hn', 'muse:hn', -21.5, final=True, send=.15, pan=-.15, width=.4); tm = B.part('tm', 'muse:timp', -25, final=True, send=.1, width=.4)
for b in range(40):                                                          # violins: running quavers through the chord
    for i in range(8): w = voicing(B.chord_at(b * 4 + i / 2), 77, 4); vn.add(b * 4 + i / 2, .5, w[[0, 1, 2, 3, 2, 1, 2, 1][i] % len(w)], 100)
for t, d, sym in B.chords: v = voicing(sym, 60, 3); hn.add(t, d * .95, v[2] if t % 16 < 8 else v[1], 100); r = B.bass_root(sym, 41); tm.add(t, .5, r, 100); tm.add(t + d / 2, .5, r, 88)
if __name__ == '__main__': B.finish(lead=('lead', 'top'))
