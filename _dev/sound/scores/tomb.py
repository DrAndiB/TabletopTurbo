"""Inside the pyramid: a dark baladi in E hijaz, 4/4, 132 bpm, 32 bars (58.181818 s). Original material.
A (0-7) the oboe's crooked march, B (8-15) it creeps, A, C (24-31) echoes between oboe and zither. Muse Sounds oboe, cellos
and basses as the drone, lute, frame drum and darbuka. Final lap: zither on the tune, trombones, more drums."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from band import *

Ac, Bc, Cc = 'E F E E Dm F Dm E'.split(), 'Am Dm Am E Am F Dm E'.split(), 'F E Dm E F E Dm E7'.split()
B = Band('tomb', 132, 32, Ac + Bc + Ac + Cc, target=-16.3, scale={4, 5, 8, 9, 11, 0, 2})
A = ["E5:.75 F5:.25 E5:.5 D5:.5 C5:.5 B4:.5 G#4:1", "A4:.75 C5:.25 F5:.5 E5:.5 C5:1 A4:1", "B4:.75 C5:.25 B4:.5 A4:.5 G#4:.5 A4:.5 B4:1", "E4:.5 G#4:.5 B4:.5 D5:.5 E5:1 r:1",
     "F5:.75 E5:.25 D5:.5 F5:.5 A5:1 F5:1", "C5:.75 A4:.25 C5:.5 F5:.5 E5:.5 C5:.5 A4:1", "D5:.5 F5:.5 E5:.5 D5:.5 C5:.5 D5:.5 A4:1", "B4:.5 G#4:.5 F4:.5 G#4:.5 E4:1 r:1"]
T = ["r:1 A4:.5 B4:.5 C5:1 E5:1", "D5:1.5 C5:.5 A4:2", "r:1 C5:.5 B4:.5 A4:1 C5:1", "B4:1.5 A4:.5 G#4:2", "E5:1.5 C5:.5 A4:1 C5:1", "A5:1.5 F5:.5 C5:2", "F5:1 E5:1 D5:1 A4:1", "G#4:1 B4:1 E5:1.5 r:.5"]
C = ["C5:.5 F5:.5 E5:.5 F5:.5 C5:1 A4:1", "B4:.5 E5:.5 D5:.5 E5:.5 B4:1 G#4:1", "A4:.5 D5:.5 C5:.5 D5:.5 F5:1 D5:1", "E5:.5 D5:.5 C5:.5 B4:.5 G#4:1 r:1",
     "A5:.5 F5:.5 E5:.5 F5:.5 C5:1 F5:1", "G#5:.5 E5:.5 D5:.5 E5:.5 B4:1 E5:1", "F5:.5 D5:.5 C5:.5 D5:.5 A4:1 D5:1", "B4:.5 C5:.5 D5:.5 B4:.5 G#4:.5 B4:.5 D5:1"]
lead = B.part('lead', 'muse:ob', -18.5, send=.25, width=.35); oud = B.part('oud', OUD, -22, send=.15, pan=-.25, width=.4); echo = B.part('echo', QANUN, -24, send=.3, pan=.3, width=.5)
dr = B.part('dr', 'muse:vc', -24, send=.15, width=.5); bass = B.part('bass', 'muse:cb', -25, send=.05, width=.4); kit = B.part('kit', 'kit:darb', -20.5, send=.2, width=.7)
lead.ride = [(8, 12, 2)]; B.tune(lead, 0, A + T + A + C); B.comp_(oud, 'x.x...x.x.x...x.', 57, 3, 88)
for b in range(24, 32):                                                      # the zither answers half a bar later, softer
    for a, d, m, v in [x for x in lead.notes if b * 4 <= x[0] < b * 4 + 2]:
        if m % 12 in {(chord(B.chord_at(b * 4))[0] + i) % 12 for i in chord(B.chord_at(b * 4))[1]}: echo.add(a + 2, d, m, 78)
for t, d, sym in B.chords: r = B.bass_root(sym, 40); dr.add(t, d * .95, r + 12, 82); bass.add(t, d * .95, r, 84)
B.drums(kit, range(32), kick='x.x.....x.......', snare='......x.....x...', rim='....o...o.o...oo', ltom='x.x.....x.......', tamb='....o.......o...'); B.drums(kit, [7, 15, 23, 31], mtom='........x.x.xxxx'); B.drums(kit, [0, 8, 16, 24], crash='x...............')
q = B.part('q', QANUN, -21.5, final=True, send=.25, pan=.25, width=.5); tb = B.part('tb', 'muse:tbn', -23, final=True, send=.2, pan=-.2, width=.4); fk = B.part('fk', 'kit:darb', -24, final=True, send=.15)
B.tune(q, 0, A + T + A + C)
for t, d, sym in B.chords: r = B.bass_root(sym, 45); tb.add(t, 1.4, r, 100, ['accent']); tb.add(t + 2, 1.4, r + 7 if r + 7 < 60 else r, 92)
B.drums(fk, range(32), shaker='x.xxx.xxx.xxx.xx', htom='......x.....x.x.', clap='....x.......x...')
if __name__ == '__main__': B.finish(lead=('lead',))
