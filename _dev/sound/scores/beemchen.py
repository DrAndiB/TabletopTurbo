"""Round the tree: a music-box song in C major, 4/4, 120 bpm, 32 bars (64.0 s). Original material.
A (0-7) little steps up the chord, B (8-15) wider over F, A, C (24-31) starts in A minor and comes home.
Celesta over harp, plucked cellos and basses, soft violas, sleigh bells. Final lap: a women's choir, flute, glockenspiel."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc, Cc = ['C', 'G', 'Am', 'F', 'C', 'G', 'F G', 'C'], 'F C Dm G Am F D7 G7'.split(), 'Am Em F C Dm C G7 C'.split()
B = Band('beemchen', 120, 32, Ac + Bc + Ac + Cc, target=-15.7, scale={0, 2, 4, 5, 7, 9, 11, 6})
A = ["E5:.5 G5:.5 C6:1 B5:.5 C6:.5 G5:1", "D5:.5 G5:.5 B5:1 A5:.5 B5:.5 G5:1", "C5:.5 E5:.5 A5:1 G5:.5 A5:.5 E5:1", "F5:1 A5:1 C6:2", "E6:1 D6:.5 C6:.5 G5:1 E5:1", "D6:1 C6:.5 B5:.5 G5:1 D5:1", "A5:.5 C6:.5 F5:1 B5:.5 D6:.5 G5:1", "C6:2 r:.5 G5:.5 A5:.5 B5:.5"]
T = ["A5:1 F5:1 C6:1 A5:1", "G5:1 E5:1 C5:2", "F5:.5 A5:.5 D6:1 C6:.5 A5:.5 F5:1", "B5:1 D6:1 G5:2", "E6:.5 C6:.5 A5:1 E5:1 A5:1", "F5:.5 A5:.5 C6:.5 F6:.5 E6:1 C6:1", "D6:1 A5:.5 C6:.5 F#5:1 A5:1", "G5:.5 B5:.5 D6:.5 F6:.5 D6:1 B5:1"]
C = ["E6:1.5 D6:.5 C6:1 A5:1", "B5:1.5 A5:.5 G5:1 E5:1", "A5:.5 G5:.5 F5:1 C6:1 A5:1", "G5:.5 C6:.5 E6:1 C6:2", "D6:.5 C6:.5 A5:1 F5:1 D5:1", "E5:.5 G5:.5 C6:1 G5:1 E5:1", "F5:.5 G5:.5 B5:.5 D6:.5 F6:1 B5:1", "C6:1 G5:.5 E5:.5 C5:1 r:1"]
M = A + T + A + C
cel = B.part('cel', 'muse:cel#Celesta', -18, send=.2, width=.6); box = B.part('box', 'muse:cel#Celesta', -23, send=.25, width=.6); harp = B.part('harp', 'muse:hp#Harp', -21, send=.2, pan=-.25, width=.5); vn = B.part('vn', 'muse:vn1#Violin 1 Solo', -23, send=.2, pan=.2, width=.4)
va = B.part('va', 'muse:va', -26, send=.2, pan=.15, width=.5); vc = B.part('vc', 'muse:vc:pizz.', -22, send=.08, width=.4); bass = B.part('bass', 'muse:cb:pizz.', -21, send=.05, width=.4); kit = B.part('kit', 'kit:xmas', -24, send=.12, width=.7)
B.tune(cel, 0, M); B.tune(box, 0, M, shift=12, vel=80); B.tune(vn, 8, T, shift=-12, vel=84); B.tune(vn, 24, C, shift=-12, vel=88)
B.arp(harp, 62, step=.5, shape='updown', n=4, vel=80); B.bassline(bass, 40, 'oompah', 94); B.bassline(vc, 52, 'rootfifth', 80)
for t, d, sym in B.chords: va.add(t, d * .98, voicing(sym, 62, 2)[1], 74)
B.drums(kit, range(32), kick='x.......o.......', tamb='x...x...x...x...', shaker='..o...o...o...o.'); B.drums(kit, [b for b in range(32) if b // 8 in (1, 3)], ohat='........x.......', rim='....o.......o...'); B.drums(kit, [0, 8, 16, 24], crash='x...............'); B.drums(kit, [7, 15, 23, 31], tamb='x.x.x.x.x.x.x.x.')
ch = B.part('ch', 'muse:sop#Women', -21.5, final=True, send=.25, width=.6); fl = B.part('fl', 'muse:fl#Flute 1', -21.5, final=True, send=.2, pan=.15, width=.4); glk = B.part('glk', 'muse:glk', -25, final=True, send=.2, pan=-.2, width=.5); fk = B.part('fk', 'kit:xmas', -27, final=True, send=.1)
for t, d, sym in B.chords: ch.add(t, d * .97, voicing(sym, 69, 3)[1], 92)
B.tune(fl, 0, M); B.arp(glk, 84, step=.5, shape='down', n=3, vel=78); B.drums(fk, range(32), tamb='x.x.x.x.x.x.x.x.', snare='....o..o....o.oo')
if __name__ == '__main__': B.finish(lead=('cel', 'box', 'vn'))
