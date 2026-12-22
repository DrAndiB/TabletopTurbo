"""The Nile: a lilting saidi in A hijaz, 4/4, 104 bpm, 24 bars (55.384615 s). Original material.
An airy recorder in the ney's place, a lute strumming, Muse strings holding, darbuka. Final lap: the zither shadows the tune."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from band import *

Ac, Bc = 'A Bb A Dm Gm Dm Bb A'.split(), ['Dm', 'Dm', 'Bb', 'A', 'Dm', 'Gm', 'Bb A', 'A']
B = Band('nile', 104, 24, Ac + Bc + Ac, target=-17.0, scale={9, 10, 1, 2, 4, 5, 7}); B.flats = True
A = ["E5:2 F5:.5 E5:.5 D5:.5 C#5:.5", "D5:2.5 r:.5 Bb4:.5 D5:.5", "C#5:1.5 D5:.5 E5:1 C#5:1", "D5:1 F5:.5 E5:.5 D5:1.5 r:.5", "G5:2 F5:.5 E5:.5 D5:1", "F5:1.5 E5:.5 D5:1 A4:1", "Bb4:1 D5:.5 F5:.5 E5:.5 D5:.5 C#5:.5 Bb4:.5", "A4:3 r:1"]
T = ["A4:.5 D5:.5 F5:1 E5:1 D5:1", "F5:.5 G5:.5 A5:2 r:1", "G5:.5 F5:.5 D5:1 F5:1.5 E5:.5", "E5:2 C#5:1 A4:1", "D5:1 F5:1 A5:1 G5:.5 F5:.5", "G5:1.5 F5:.5 D5:1 Bb4:1", "D5:.5 F5:.5 E5:.5 D5:.5 C#5:.5 E5:.5 C#5:.5 Bb4:.5", "A4:1.5 Bb4:.25 C#5:.25 E5:1 r:1"]
lead = B.part('lead', 'vcsl:Baroque Alto Recorder|SusVib', -18.5, send=.35, width=.4); oud = B.part('oud', OUD, -22.5, send=.15, pan=-.3, width=.4)
s1 = B.part('s1', 'muse:va', -25, send=.15, width=.5); s2 = B.part('s2', 'muse:vc', -26, send=.15, width=.5); bass = B.part('bass', 'muse:cb:pizz.', -22, send=.05, width=.4); kit = B.part('kit', 'kit:darb', -21, send=.15, width=.7)
B.tune(lead, 0, A + T + A, legato=.98); B.comp_(oud, 'x..x..x.x..x..x.', 60, 3, 86)
for t, d, sym in B.chords:
    v = voicing(sym, 62, 3); s1.add(t, d * .95, v[2], 72); s2.add(t, d * .95, v[0] if v[0] < 60 else v[0] - 12, 72); r = B.bass_root(sym, 33); r += 12 if r < 38 else 0; bass.add(t, 1.4, r, 92)
    if d >= 4: bass.add(t + 1.5, .9, r, 84); bass.add(t + 3, .9, r + 7 if r < 44 else r - 5, 84)
B.drums(kit, range(24), kick='x.....x.x.......', snare='..x.........x...', rim='....o.oo..o.o.oo', tamb='....x.......x...'); B.drums(kit, [7, 15, 23], mtom='......x.x.x.x.xx'); B.drums(kit, [0, 8, 16], crash='x...............')
q = B.part('q', QANUN, -21.5, final=True, send=.25, pan=.25, width=.5); q2 = B.part('q2', QANUN, -25, final=True, send=.25, pan=.4, width=.5); fk = B.part('fk', 'kit:darb', -25, final=True, send=.1)
B.tune(q, 0, A + T + A); B.arp(q2, 72, step=.25, shape='updown', n=4, vel=74); B.drums(fk, range(24), shaker='x.xxx.xxx.xxx.xx', ltom='x.....x.x.......', clap='....x.......x...')
if __name__ == '__main__': B.finish(lead=('lead',))
