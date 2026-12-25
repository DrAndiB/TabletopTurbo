"""Saint Barbara's day in the mine: a miners' brass band in B flat, 4/4, 108 bpm, 28 bars (62.222222 s). Original material.
A (0-7) a broad tune for the cornets, B (8-15) higher over E flat, A with the euphonium against it, and a four-bar call.
Trumpets, horns on the off-beat, euphonium, tuba, field drum, bass drum. Final lap: trombones, bell lyre, the full drum corps."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc = 'Bb F7 Bb Eb Bb Gm C7 F7'.split(), 'Eb Bb Cm F7 Gm Eb F7 Bb'.split()
B = Band('barbara', 108, 28, Ac + Bc + Ac + 'Gm Cm Eb F7'.split(), target=-17, scale={10, 0, 2, 3, 5, 7, 9, 4}); B.flats = True
A = ["F4:1 Bb4:1 D5:.75 C5:.25 Bb4:1", "C5:1 Eb5:1 A4:2", "Bb4:.75 C5:.25 D5:1 F5:1 D5:1", "G5:1.5 F5:.5 Eb5:1 Bb4:1", "F5:1 D5:.75 F5:.25 Bb5:1 F5:1", "G5:.75 F5:.25 D5:1 Bb4:1 D5:1", "E5:1 G5:.75 E5:.25 C5:1 Bb4:1", "A4:.5 C5:.5 F5:.5 Eb5:.5 C5:1 r:1"]
T = ["G5:1.5 Eb5:.5 Bb4:1 Eb5:1", "F5:1.5 D5:.5 Bb4:2", "Eb5:.5 D5:.5 C5:1 G5:1 Eb5:1", "F5:.75 F5:.25 A5:1 F5:2", "G5:1 Bb5:1 D5:1 G5:1", "Eb5:.75 F5:.25 G5:1 Bb5:1 G5:1", "F5:.5' F5:.5' Eb5:.5' C5:.5' A4:1 C5:1", "Bb4:1 D5:.5 F5:.5 Bb5:1 r:1"]
Z = ["Bb5:1 G5:1 D5:1 G5:1", "Eb5:1 G5:1 C5:2", "G5:.75 G5:.25 Bb5:1 G5:1 Eb5:1", "F5:.5' F5:.5' A5:.5' F5:.5' Eb5:.5' C5:.5' A4:1"]
E1 = ["D4:1 F4:1 Bb3:2", "A3:1 C4:1 F4:2", "F4:1 Bb4:1 F4:2", "Eb4:1 G4:1 Bb4:2", "D4:1 F4:1 D4:2", "Bb3:1 D4:1 G4:2", "G4:1 E4:1 C4:2", "F4:1 Eb4:1 C4:1 r:1"]
M = A + T + A + Z
tp = B.part('tp', 'muse:tpt', -18.5, send=.18, width=.4); tp2 = B.part('tp2', 'muse:tpt#Trumpet', -23, send=.18, pan=.25, width=.4); eu = B.part('eu', 'muse:tbn#Euphonium', -21.5, send=.15, pan=-.15, width=.4); hn = B.part('hn', 'muse:hn', -23, send=.15, pan=-.3, width=.4); tba = B.part('tba', 'muse:tba', -20.5, send=.08, width=.4)
sd = B.part('sd', 'muse:sd', -25, send=.12, width=.5); bd = B.part('bd', 'kit:xmas', -23, send=.12, width=.6)
B.tune(tp, 0, M); B.under(tp, tp2, 3, -8); B.tune(eu, 0, E1, vel=84); B.tune(eu, 8, T, shift=-12, vel=88); B.tune(eu, 16, E1, vel=96); B.tune(eu, 24, Z, shift=-12)
B.comp_(hn, '..x...x...x...x.', 60, 3, 86, length=.35); B.bassline(tba, 34, 'oompah', 98)
for b in range(28):
    for t in ((0, 1, 1.5, 2, 3, 3.5) if b % 4 < 3 else (0, .5, 1, 1.5, 2, 2.25, 2.5, 2.75, 3, 3.25, 3.5, 3.75)): sd.add(b * 4 + t, .2, 60, 96 if t in (0, 2) else 78)
B.drums(bd, range(28), kick='x.......x.......', hat='....x.......x...'); B.drums(bd, [0, 8, 16, 24], crash='x...............'); B.drums(bd, range(24, 28), kick='x...x...x...x...')
tb = B.part('tb', 'muse:tbn', -21.5, final=True, send=.15, pan=.2, width=.4); lyre = B.part('lyre', 'muse:glk', -24, final=True, send=.2, width=.5); cy = B.part('cy', 'muse:cym', -28, final=True, send=.1, width=.5); fk = B.part('fk', 'kit:xmas', -27, final=True, send=.1)
B.tune(lyre, 0, M, shift=12)
for t, d, sym in B.chords:
    v = voicing(sym, 55, 3); tb.add(t, .7, v[1], 100); tb.add(t + 1.5, .4, v[1], 90); tb.add(t + 2, 1.6, v[2], 98)
for b in range(28): cy.add(b * 4, .5, 60, 96); cy.add(b * 4 + 2, .5, 60, 80)
B.drums(fk, range(28), snare='x.xxx.xxx.xxx.xx', tamb='....x.......x...')
if __name__ == '__main__': B.finish(lead=('tp', 'tp2'))
