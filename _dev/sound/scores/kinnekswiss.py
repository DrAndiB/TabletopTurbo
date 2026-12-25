"""The ice rink in the park: a gliding skating tune in A major, 4/4, 116 bpm, 28 bars (57.931034 s). Original material.
A (0-7) long strides, each ending higher, B (8-15) round the bend in smaller steps, A, and four bars that lead back.
Violins and glockenspiel sing, steel guitar and celesta sparkle, electric bass and a pop kit. Final lap: harp runs, sleigh bells, horns."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc = ['A', 'E', 'F#m', 'D', 'A', 'E', 'D E', 'A'], 'D A Bm E F#m D Bm E7'.split()
B = Band('kinnekswiss', 116, 28, Ac + Bc + Ac + ['D', 'E', 'C#m F#m', 'Bm E7'], target=-16, scale={9, 11, 1, 2, 4, 6, 8})
A = ["E5:1.5 F#5:.5 A5:2", "G#5:1.5 F#5:.5 E5:1 B4:1", "C#5:1.5 F#5:.5 A5:1 C#6:1", "B5:1 A5:1 F#5:2", "E5:1.5 A5:.5 C#6:2", "B5:1.5 A5:.5 G#5:1 E5:1", "F#5:.5 A5:.5 D6:1 C#6:.5 B5:.5 G#5:1", "A5:3 r:1"]
T = ["A5:1.5 B5:.5 A5:.5 F#5:.5 D5:1", "E5:1 A5:1 C#6:2", "D6:1.5 C#6:.5 B5:.5 A5:.5 F#5:1", "G#5:1 B5:1 E5:2", "A5:.5 C#6:.5 F#6:1 E6:.5 C#6:.5 A5:1", "D6:.5 C#6:.5 A5:1 F#5:1 A5:1", "B5:1 D6:.5 C#6:.5 B5:1 F#5:1", "G#5:.5 B5:.5 D6:1 B5:1 G#5:1"]
Z = ["F#5:1 A5:1 D6:1 F#6:1", "E6:1.5 D6:.5 B5:1 G#5:1", "E5:.5 G#5:.5 C#6:1 A5:.5 F#5:.5 C#5:1", "D5:.5 F#5:.5 B5:1 G#5:.5 B5:.5 D6:1"]
M = A + T + A + Z
vn = B.part('vn', 'muse:vn1', -19, send=.2, width=.4); glk = B.part('glk', 'muse:glk', -23.5, send=.25, width=.5); cel = B.part('cel', 'muse:cel#Celesta', -23.5, send=.2, pan=.3, width=.5); gtr = B.part('gtr', 'muse:nylon#Acoustic Steel Picked', -23, send=.1, pan=-.3, width=.5)
pad = B.part('pad', 'muse:va', -27, send=.2, width=.5); bass = B.part('bass', 'muse:ebass#Electric Bass', -20.5, send=.02, width=.4); kit = B.part('kit', 'muse:kit', -21.5, send=.06, width=.6)
B.tune(vn, 0, M, legato=.98); B.tune(glk, 0, M, shift=12); B.arp(cel, 76, step=.5, shape='updown', n=4, vel=80); B.arp(gtr, 62, step=.5, shape='alberti', n=4, vel=86)
for t, d, sym in B.chords: pad.add(t, d * .98, voicing(sym, 62, 2)[0], 76)
B.bassline(bass, 40, 'root8', 96)
B.drums(kit, range(28), kick='x.....x.x.......', snare='....x.......x...', hat='x.x.x.x.x.x.x.x.'); B.drums(kit, [7, 15, 23, 27], htom='............x...', mtom='.............x..', ltom='..............xx'); B.drums(kit, [0, 8, 16, 24], crash='x...............')
harp = B.part('harp', 'muse:hp#Harp', -23, final=True, send=.2, pan=-.2, width=.5); hn = B.part('hn', 'muse:hn', -23, final=True, send=.2, width=.4); fk = B.part('fk', 'kit:xmas', -24.5, final=True, send=.1)
B.arp(harp, 74, step=.25, shape='updown', n=4, vel=84, span=2); B.drums(fk, range(28), tamb='x...x...x...x...', shaker='..o...o...o...o.')
for t, d, sym in B.chords: hn.add(t, d * .95, voicing(sym, 61, 3)[1], 90)
if __name__ == '__main__': B.finish(lead=('vn', 'glk'))
