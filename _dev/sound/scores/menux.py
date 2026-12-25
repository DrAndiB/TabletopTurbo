"""Christmas menu theme (title and lobby of Gudde Rutsch!): D major, 4/4, 108 bpm, 32 bars (71.111111 s). Original material.
A (0-7) celesta and glockenspiel, B (8-15) violins take the tune, A, C (24-31) a women's choir and a flute. Harp, strings, plucked
basses, sleigh bells. No final layer (menus only)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc, Cc = 'D G D A7 D G A7 D'.split(), 'G D Em A7 Bm G A7 D'.split(), 'Bm F#m G D Em D A7 D'.split()
B = Band('menux', 108, 32, Ac + Bc + Ac + Cc, target=-16.4, scale={2, 4, 6, 7, 9, 11, 1})
A = ["F#5:.5 A5:.5 D6:1.5 C#6:.5 A5:1", "B5:1 G5:.5 B5:.5 D6:1 B5:1", "A5:1.5 F#5:.5 D5:1 F#5:1", "E5:.5 G5:.5 A5:1 C#6:2", "D6:1 C#6:.5 D6:.5 A5:1 F#5:1", "G5:.5 B5:.5 E6:1 D6:1 B5:1", "A5:.5 C#6:.5 E6:1 C#6:.5 B5:.5 G5:1", "A5:.5 F#5:.5 D5:1.5 r:.5 A5:.5 B5:.5"]
T = ["D6:1.5 B5:.5 G5:1 B5:1", "A5:1 F#5:1 A5:2", "G5:.5 B5:.5 E6:1 D6:.5 B5:.5 G5:1", "C#6:1 A5:1 E5:2", "F#5:.5 B5:.5 D6:1 C#6:.5 B5:.5 F#5:1", "G5:1 B5:.5 D6:.5 G6:1 D6:1", "E6:1 C#6:.5 A5:.5 G5:1 C#6:1", "D6:2 r:1 A5:.5 B5:.5"]
C = ["B5:1.5 C#6:.5 D6:1 F#6:1", "E6:.5 C#6:.5 A5:1 F#5:2", "G5:.5 B5:.5 D6:1 E6:.5 D6:.5 B5:1", "A5:1 D6:1 F#6:2", "G6:1 E6:.5 D6:.5 B5:1 G5:1", "F#5:.5 A5:.5 D6:1 A5:1 F#5:1", "E5:.5 G5:.5 B5:.5 C#6:.5 E6:1 C#6:1", "D6:1.5 A5:.5 F#5:1 D5:1"]
cel = B.part('cel', 'muse:cel#Celesta', -18, send=.25, width=.6); glk = B.part('glk', 'muse:glk', -24, send=.25, pan=-.15, width=.5); vn = B.part('vn', 'muse:vn1', -20, send=.2, pan=.15, width=.6); ch = B.part('ch', 'muse:sop#Women', -20.5, send=.3, width=.6)
fl = B.part('fl', 'muse:fl#Flute 1', -22.5, send=.25, pan=.2, width=.4); harp = B.part('harp', 'muse:hp#Harp', -21, send=.25, pan=-.25, width=.6); va = B.part('va', 'muse:va', -24.5, send=.25, pan=.2, width=.6); vcs = B.part('vcs', 'muse:vc', -24.5, send=.2, pan=-.15, width=.6)
bass = B.part('bass', 'muse:cb:pizz.', -21, send=.08, width=.4); hn = B.part('hn', 'muse:hn', -26, send=.25, pan=-.3, width=.5); kit = B.part('kit', 'kit:xmas', -26, send=.15, width=.7)
B.tune(cel, 0, A + T + A + C); B.tune(glk, 0, A); B.tune(glk, 16, A, shift=12, vel=80); B.tune(vn, 8, T, vel=92); B.tune(ch, 24, C, shift=-12, vel=96); B.tune(fl, 16, A + C, vel=84)
B.arp(harp, 60, step=.5, shape='updown', n=5, vel=80); B.bassline(bass, 40, 'rootfifth', 92)
for t, d, sym in B.chords:
    v = voicing(sym, 61, 3); va.add(t, d * .98, v[1], 74); va.add(t, d * .98, v[2], 72); vcs.add(t, d * .98, v[0] - 12 if v[0] >= 60 else v[0], 76)
    if t >= 32: hn.add(t, d * .97, voicing(sym, 57, 2)[1], 76)
B.drums(kit, range(32), tamb='x...x...x...x...', shaker='..o...o...o...o.'); B.drums(kit, [0, 8, 16, 24], ohat='x...............'); B.drums(kit, [b for b in range(16, 32)], kick='o.......o.......')
if __name__ == '__main__': B.finish(lead=('cel', 'glk', 'vn', 'ch', 'fl'))
