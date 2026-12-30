"""Long Grass: a bluegrass breakdown in G major, 4/4, 144 bpm, 32 bars (53.333333 s). Original material.
A (0-7) a flat-picked tune over banjo rolls, B (8-15) the fiddle leans in on C, A, C (24-31) runs home with a blue third.
Steel guitar and violin (Muse Sounds), strumstick rolls (VCSL, CC0; the nearest to a banjo), upright bass, brushes-light kit.
Final lap: the fiddle doubles the tune, harmonica chords, claps."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc, Cc = 'G G C G G Em D D'.split(), 'C G C G C G A D'.split(), ['G', 'C', 'G', 'D', 'G', 'C', 'G D', 'G']
B = Band('longgrass', 144, 32, Ac + Bc + Ac + Cc, target=-15.5, scale={7, 9, 11, 0, 2, 4, 6, 1, 10})
A = ["D5:1 B4:.5 D5:.5 G5:1 D5:1", "E5:.5 D5:.5 B4:.5 A4:.5 G4:1 B4:1", "C5:1 E5:.5 G5:.5 E5:.5 D5:.5 C5:1", "B4:.5 D5:.5 G5:.5 B5:.5 A5:.5 G5:.5 D5:1", "D5:1 B4:.5 D5:.5 G5:1 D5:1", "E5:.5 G5:.5 B5:.5 G5:.5 E5:.5 D5:.5 B4:1", "A4:.5 D5:.5 F#5:1 A5:.5 F#5:.5 D5:1", "E5:.5 F#5:.5 G5:.5 A5:.5 F#5:.5 E5:.5 D5:1"]
T = ["G5:1.5 E5:.5 C5:1 E5:1", "D5:.5 G5:.5 B5:1 D5:2", "G5:1.5 E5:.5 C5:1 G5:1", "B5:.5 A5:.5 G5:1 D5:2", "E5:.5 G5:.5 C6:1 G5:.5 E5:.5 C5:1", "D5:.5 B4:.5 G4:1 B4:.5 D5:.5 G5:1", "C#5:.5 E5:.5 A5:1 G5:.5 E5:.5 C#5:1", "D5:1 F#5:.5 A5:.5 D6:1 C6:1"]
C = ["G5:.5 F#5:.5 G5:.5 B5:.5 D5:1 G5:1", "E5:.5 D5:.5 E5:.5 G5:.5 C5:1 E5:1", "D5:.5 A#4:.5 B4:.5 D5:.5 G4:1 B4:1", "A4:.5 D5:.5 E5:.5 F#5:.5 A5:1 F#5:1", "G5:.5 F#5:.5 G5:.5 B5:.5 D6:1 B5:1", "C6:.5 B5:.5 A5:.5 G5:.5 E5:1 C5:1", "B4:.5 D5:.5 G5:.5 B5:.5 A5:.5 F#5:.5 D5:1", "G5:1 D5:.5 B4:.5 G4:1 r:1"]
M = A + T + A + C
gtr = B.part('gtr', 'muse:nylon#Acoustic Steel Picked', -18.5, send=.12, width=.4); bj = B.part('bj', 'vcsl:Strumstick/Finger', -23, send=.1, pan=.35, width=.4); vn = B.part('vn', 'muse:vn1#Violin 1 Solo', -20, send=.18, pan=-.2, width=.4)
chop = B.part('chop', 'muse:nylon#Acoustic Steel Plucked', -24.5, send=.08, pan=-.35, width=.4); bass = B.part('bass', 'muse:cb:pizz.', -20, send=.04, width=.4); kit = B.part('kit', 'muse:kit', -24.5, send=.06, width=.6)
B.tune(gtr, 0, M, vel=98); gtr.ride = [(8, 16, -3)]; B.tune(vn, 8, T, vel=96, legato=.98)
vn2 = Band('x', 144, 32, Ac + Bc + Ac + Cc).part('u', 'muse:vn1', 0); B.tune(vn2, 24, C); B.under(vn2, vn, 3, -6)      # a third below in the last eight
for t, d, sym in B.chords:                                             # banjo rolls: 3 + 3 + 2 sixteenths, twice a bar
    v = voicing(sym, 67, 4); q = [v[1], v[2], v[3], v[1], v[2], v[3], v[0], v[3]]
    for i in range(int(d * 4)): bj.add(t + i / 4, .24, q[i % 8], 96 if i % 8 in (0, 3, 6) else 74)
    r = B.bass_root(sym, 38)
    for i in range(int(d)):
        if i % 2 == 0: bass.add(t + i, .9, r if i % 4 == 0 else (r + 7 if r < 43 else r - 5), 98)
B.comp_(chop, '..x...x...x...xo', 62, 4, 92, length=.2)
B.drums(kit, range(32), kick='x.......x.......', rim='....x.......x...', hat='..x...x...x...x.'); B.drums(kit, [7, 15, 23, 31], snare='........x.xxx.xx'); B.drums(kit, [0, 8, 16, 24], crash='x...............')
fd = B.part('fd', 'muse:vn1#Violin 1 Solo', -20.5, final=True, send=.18, pan=-.15, width=.4); hm = B.part('hm', 'vcsl:Harmonica-Hohner-Super64|_Vib_[A-G]', -25, final=True, send=.15, pan=.25, width=.4); fk = B.part('fk', 'kit:darb', -26, final=True, send=.12)
B.tune(fd, 0, A, vel=100); B.tune(fd, 8, T, shift=0, vel=100); B.tune(fd, 16, A + C, vel=100); B.comp_(hm, 'x.....x.........', 66, 3, 88); B.drums(fk, range(32), clap='....x.......x...', tamb='..x...x...x...x.')
if __name__ == '__main__': B.finish(lead=('gtr', 'vn'))
