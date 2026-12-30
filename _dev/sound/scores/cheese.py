"""The Big Cheese: an Alpine polka in C major, 4/4, 134 bpm, 32 bars (57.313433 s). Original material.
A (0-7) the accordion hops, A again with a clarinet a third below, B (16-23) a broad trio on F, C (24-31) mice on tiptoe in A minor
(xylophone, plucked violins, bassoon), and the cat's low clarinet between them. Accordion from MuseScore Basic, the rest Muse Sounds.
Final lap: flute on top, trumpets, claps."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc, Cc = 'C C G7 G7 G7 G7 C C'.split(), 'F F C C G7 G7 C C'.split(), 'Am E Am E F C D G7'.split()
B = Band('cheese', 134, 32, Ac + Ac + Bc + Cc, target=-15.5, scale={0, 2, 4, 5, 7, 9, 11, 8, 6})
A = ["G5:.5 E5:.5 G5:.5 E5:.5 C5:1 E5:1", "G5:.5 A5:.5 G5:.5 F5:.5 E5:2", "F5:.5 D5:.5 F5:.5 D5:.5 B4:1 D5:1", "F5:.5 G5:.5 F5:.5 E5:.5 D5:2", "D5:.5 G5:.5 B5:1 A5:.5 G5:.5 F5:1", "E5:.5 F5:.5 D5:1 B4:1 G4:1", "C5:.5 E5:.5 G5:.5 C6:.5 B5:.5 A5:.5 G5:.5 E5:.5", "C5:1 E5:1 C5:1 r:1"]
A2 = A[:4] + ["B5:.5 C6:.5 D6:1 B5:1 G5:1", "A5:.5 B5:.5 G5:.5 F5:.5 D5:1 F5:1", "E5:.5 G5:.5 C6:.5 E6:.5 D6:.5 C6:.5 A5:.5 G5:.5", "C6:1 G5:1 C6:1 r:1"]
T = ["A5:1.5 G5:.5 F5:1 C5:1", "F5:1 A5:1 C6:2", "G5:1.5 F5:.5 E5:1 C5:1", "E5:1 G5:1 C6:2", "B5:1.5 A5:.5 G5:1 D5:1", "F5:1 A5:1 B5:1 D6:1", "C6:.5 B5:.5 C6:.5 D6:.5 E6:1 C6:1", "G5:1 E5:1 C5:1 r:1"]
C = ["A4:.5' r:.5 C5:.5' r:.5 E5:.5' r:.5 C5:.5' r:.5", "B4:.5' r:.5 G#4:.5' r:.5 E4:1 r:1", "A4:.5' r:.5 C5:.5' r:.5 E5:.5' r:.5 A5:.5' r:.5", "G#5:.5' r:.5 B5:.5' r:.5 E5:1 r:1", "F5:.5' A5:.5' C6:.5' A5:.5' F5:.5' A5:.5' C5:1", "E5:.5' G5:.5' C6:.5' G5:.5' E5:.5' G5:.5' C5:1", "D5:.5' F#5:.5' A5:.5' C6:.5' A5:1 F#5:1", "G5:.5' G5:.5' B5:.5' D6:.5' F6:1 D6:1"]
CAT = ["r:4", "r:2 E3:.5 G#3:.5 B3:1", "r:4", "r:2 B3:.5 G#3:.5 E3:1", "r:4", "r:4", "D3:2 F#3:1 A3:1", "G3:3 r:1"]
acc = B.part('acc', 'basic:acc', -17, send=.12, width=.6); sq = B.part('sq', 'basic:acc', -25, send=.08, pan=.3, width=.5); cl = B.part('cl', 'muse:cl', -22, send=.15, pan=-.2, width=.4); gtr = B.part('gtr', 'muse:nylon#Acoustic Steel Picked', -25.5, send=.08, pan=-.35, width=.4)
tb = B.part('tb', 'muse:tba', -20, send=.08, width=.4); kit = B.part('kit', 'muse:kit', -23.5, send=.06, width=.6); xy = B.part('xy', 'muse:xyl#Xylophone', -20.5, send=.18, pan=.1, width=.5); pz = B.part('pz', 'muse:vn1:pizz.', -21.5, send=.15, pan=-.15, width=.5); bn = B.part('bn', 'muse:bn', -23, send=.15, pan=.2, width=.4); cat = B.part('cat', 'muse:cl', -21.5, send=.2, pan=-.3, width=.4)
NOTC = lambda b: b < 24
B.tune(acc, 0, A + A2 + T, vel=98); B.tune(acc, 28, C[4:], vel=78); acc.ride = [(28, 32, -5)]; u = Band('x', 134, 32, Ac + Ac + Bc + Cc).part('u', 'muse:cl', 0); B.tune(u, 8, A2 + T); B.under(u, cl, 3, -4)
B.tune(xy, 24, C, shift=12, vel=100); B.tune(pz, 24, C, vel=100); B.tune(bn, 24, C, shift=-24, vel=84); B.tune(cat, 24, CAT, vel=96)
B.comp_(sq, '....x.......x...', 64, 3, 88, length=.4, only=NOTC); B.comp_(gtr, '..x...x...x...x.', 60, 4, 86, length=.25, only=NOTC); B.comp_(gtr, '....x.......x...', 60, 3, 80, length=.2, only=lambda b: not NOTC(b))
for t, d, sym in B.chords:
    r = B.bass_root(sym, 34); f = r + 7 if r < 40 else r - 5
    for i in range(0, int(d), 2): tb.add(t + i, .7 if NOTC(t // 4) else .35, r if i % 4 == 0 else f, 98 if NOTC(t // 4) else 74)
B.drums(kit, range(24), kick='x.......x.......', snare='....x.......x...', hat='..x...x...x...x.'); B.drums(kit, range(24, 28), rim='....x.......x...', hat='x...x...x...x...'); B.drums(kit, range(28, 32), kick='x.......x.......', rim='....x.......x...', hat='..x...x...x...x.')
B.drums(kit, [7, 15, 23], snare='........x.x.xxxx'); B.drums(kit, [31], snare='x.x.x.x.xxxxxxxx'); B.drums(kit, [0, 8, 16], crash='x...............')
fl = B.part('fl', 'muse:fl#Flute 1', -21, final=True, send=.18, pan=-.2, width=.4); tp = B.part('tp', 'muse:tpt', -22, final=True, send=.18, pan=.2, width=.4); fk = B.part('fk', 'kit:darb', -26, final=True, send=.1); glk = B.part('glk', 'muse:glk', -26, final=True, send=.2)
B.tune(fl, 0, A + A2 + T, shift=12, vel=92); B.tune(fl, 24, C, shift=12, vel=88); B.tune(glk, 16, T + C, shift=12, vel=80); B.drums(fk, range(32), clap='....x.......x...', tamb='..x...x...x...x.')
for t, d, sym in B.chords:
    v = voicing(sym, 65, 2)[1]
    for a in (0, 1.5, 2): tp.add(t + a, .35 if a < 2 else 1.2, v, 92)
if __name__ == '__main__': B.finish(lead=('acc', 'xy', 'pz'))
