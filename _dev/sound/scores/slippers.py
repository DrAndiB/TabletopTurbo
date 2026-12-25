"""The slippers by the door: a toy-shop march in G major, 4/4, 126 bpm, 32 bars (60.952381 s). Original material.
A (0-7) xylophone and glockenspiel strut up the chord, B (8-15) a longer line, A with a piccolo on top, C (24-31) question and
answer. Bassoons and plucked basses underneath, rope snare, sleigh bells (VCSL, CC0). Final lap: trumpets, celesta runs."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc, Cc = 'G D7 G C G Em A7 D7'.split(), 'C G Am D7 Em C D7 G'.split(), 'C D Bm Em C G D7 G'.split()
B = Band('slippers', 126, 32, Ac + Bc + Ac + Cc, target=-16, scale={7, 9, 11, 0, 2, 4, 6, 1})
A = ["D5:.75 D5:.25 G5:.5 B5:.5 D6:1 B5:1", "C6:.75 B5:.25 A5:.5 F#5:.5 A5:1.5 r:.5", "B5:.75 A5:.25 G5:.5 B5:.5 D6:1 G5:1", "E5:.5 G5:.5 C6:1 B5:.5 A5:.5 G5:1",
     "D5:.75 D5:.25 G5:.5 B5:.5 D6:1 B5:1", "E6:.75 D6:.25 B5:.5 G5:.5 E5:1.5 r:.5", "C#6:.5' A5:.5' E5:.5' A5:.5' C#6:.5 D6:.5 E6:1", "D6:.5' C6:.5' A5:.5' F#5:.5' D5:1 r:1"]
T = ["E5:1 G5:1 C6:1.5 B5:.5", "B5:.5 A5:.5 G5:1 D5:2", "C6:1 B5:.5 A5:.5 E6:1.5 C6:.5", "A5:.5 B5:.5 C6:.5 A5:.5 F#5:2", "G5:1 B5:1 E6:1.5 D6:.5", "C6:.5 B5:.5 A5:.5 G5:.5 E5:1 G5:1", "F#5:.5' A5:.5' C6:.5' A5:.5' D6:1 C6:1", "B5:1 D6:.5 B5:.5 G5:1 r:1"]
C = ["G5:.5' E5:.5' G5:.5' C6:.5' E6:1 C6:1", "A5:.5' F#5:.5' A5:.5' D6:.5' F#6:1 D6:1", "D6:.5' B5:.5' F#5:.5' B5:.5' D6:1 B5:1", "E6:.75 D6:.25 B5:.5 G5:.5 E5:2", "E5:.5 G5:.5 C6:.5 E6:.5 D6:.5 C6:.5 A5:1", "B5:.5 D6:.5 G6:1 D6:.5 B5:.5 G5:1", "A5:.5' C6:.5' F#5:.5' A5:.5' D5:.5' F#5:.5' A5:.5' C6:.5'", "B5:.5 G5:.5 D5:.5 F#5:.5 G5:1 r:1"]
M = A + T + A + C
xyl = B.part('xyl', 'muse:xyl#Xylophone', -19, send=.15, width=.5); glk = B.part('glk', 'muse:glk', -23, send=.2, width=.5); picc = B.part('picc', 'muse:picc', -22, send=.2, pan=.2, width=.4); cl = B.part('cl', 'muse:cl', -22, send=.15, pan=-.2, width=.4)
bn = B.part('bn', 'muse:bn', -24, send=.1, pan=-.3, width=.4); va = B.part('va', 'muse:va:pizz.', -25, send=.12, pan=.3, width=.5); bass = B.part('bass', 'muse:cb:pizz.', -21, send=.05, width=.4); vc = B.part('vc', 'muse:vc:pizz.', -23, send=.06, width=.4); kit = B.part('kit', 'kit:xmas', -21.5, send=.12, width=.7)
B.tune(xyl, 0, M); B.tune(glk, 0, A); B.tune(glk, 16, A + C); B.tune(cl, 8, T, shift=-12); B.tune(picc, 16, A + C)
B.comp_(va, '..x...x...x...x.', 62, 3, 88, length=.3); B.bassline(bass, 38, 'oompah', 98); B.bassline(vc, 50, 'oompah', 90); B.bassline(bn, 43, 'rootfifth', 80, only=lambda b: b < 8 or b >= 16)
B.drums(kit, range(32), kick='x.......x.......', tamb='x...x...x...x...', shaker='..o...o...o...o.', snare='....o.......o.oo'); B.drums(kit, [7, 15, 23, 31], snare='x...x...x.x.xxxx'); B.drums(kit, [0, 8, 16, 24], crash='x...............'); B.drums(kit, range(8, 16), ohat='........x.......')
tp = B.part('tp', 'muse:tpt', -22, final=True, send=.15, pan=.15, width=.4); cel = B.part('cel', 'muse:cel#Celesta', -23, final=True, send=.25, pan=-.25, width=.5); fk = B.part('fk', 'kit:xmas', -26, final=True, send=.1)
B.comp_(tp, 'x..xx...x..xx...', 67, 3, 100, length=.25); B.arp(cel, 79, step=.25, shape='updown', n=4, vel=80); B.drums(fk, range(32), tamb='x.x.x.x.x.x.x.x.', snare='x.xxx.x.x.xxx.x.')
if __name__ == '__main__': B.finish(lead=('xyl', 'glk', 'picc', 'cl'))
