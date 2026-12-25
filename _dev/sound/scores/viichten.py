"""The castle road in the snow: a flute reel in E dorian, 4/4, 132 bpm, 32 bars (58.181818 s). Original material.
A (0-7) runs round the fifth, B (8-15) opens to G, A, C (24-31) turns bright on A major. Flute and piccolo over a harp, plucked
basses, frame drums (VCSL, CC0). Final lap: a fiddle on the tune, a horn drone, sleigh bells and claps."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc, Cc = ['Em', 'D', 'Em', 'Bm', 'Em', 'D', 'G D', 'Em'], 'G D Em Bm G D A B'.split(), ['A', 'Em', 'D', 'Em', 'A', 'Em', 'D B', 'Em']
B = Band('viichten', 132, 32, Ac + Bc + Ac + Cc, target=-15.5, scale={4, 6, 7, 9, 11, 1, 2, 3})
A = ["E5:.5 B4:.5 E5:.5 G5:.5 F#5:.5 E5:.5 B5:1", "A5:.5 F#5:.5 D5:.5 F#5:.5 A5:.5 B5:.5 A5:1", "G5:.5 E5:.5 B4:.5 E5:.5 G5:.5 B5:.5 E6:1", "D6:.5 B5:.5 F#5:.5 B5:.5 D6:.5 C#6:.5 B5:1", "E5:.5 B4:.5 E5:.5 G5:.5 F#5:.5 E5:.5 B5:1", "A5:.5 B5:.5 A5:.5 F#5:.5 D5:.5 E5:.5 F#5:1", "G5:.5 B5:.5 D6:.5 B5:.5 A5:.5 F#5:.5 D5:.5 F#5:.5", "E5:1 E5:.5 F#5:.5 E5:1 r:1"]
T = ["B5:1.5 A5:.5 G5:.5 A5:.5 B5:1", "D6:1.5 B5:.5 A5:.5 F#5:.5 D5:1", "G5:.5 F#5:.5 E5:1 B5:1 E6:1", "D6:.5 C#6:.5 B5:1 F#5:2", "B5:1.5 A5:.5 G5:.5 B5:.5 D6:1", "F#6:1 E6:.5 D6:.5 A5:1 F#5:1", "E5:.5 A5:.5 C#6:.5 E6:.5 C#6:1 A5:1", "B5:.5 F#5:.5 D#5:.5 F#5:.5 B5:1 r:1"]
C = ["C#6:.5 A5:.5 E5:.5 A5:.5 C#6:.5 D6:.5 E6:1", "B5:.5 G5:.5 E5:.5 G5:.5 B5:1 G5:1", "A5:.5 F#5:.5 D5:.5 F#5:.5 A5:.5 D6:.5 F#6:1", "E6:.5 D6:.5 B5:.5 G5:.5 E5:1 r:1", "E6:.5 C#6:.5 A5:.5 C#6:.5 E6:.5 F#6:.5 E6:1", "D6:.5 B5:.5 G5:.5 B5:.5 E5:1 G5:1", "F#5:.5 A5:.5 D6:.5 A5:.5 B5:.5 F#5:.5 D#5:.5 B4:.5", "E5:1 B4:.5 D5:.5 E5:1 r:1"]
M = A + T + A + C
fl = B.part('fl', 'muse:fl#Flute 1', -18.5, send=.2, width=.4); picc = B.part('picc', 'muse:picc', -24, send=.25, pan=.2, width=.4); harp = B.part('harp', 'muse:hp#Harp', -20.5, send=.2, pan=-.25, width=.5)
bass = B.part('bass', 'muse:cb:pizz.', -21, send=.05, width=.4); vc = B.part('vc', 'muse:vc:pizz.', -23, send=.06, pan=.2, width=.4); kit = B.part('kit', 'kit:darb', -21.5, send=.15, width=.7); bell = B.part('bell', 'kit:xmas', -27, send=.1, pan=.3, width=.5)
B.tune(fl, 0, M); B.tune(picc, 16, A + C); B.arp(harp, 64, step=.5, shape='updown', n=4, vel=86, span=2)
for t, d, sym in B.chords:
    r = B.bass_root(sym, 40); f = r + 7 if r < 45 else r - 5; bass.add(t, .9, r, 98); vc.add(t, .9, r + 12, 88)
    if d >= 4: bass.add(t + 1.5, .45, r, 84); bass.add(t + 2, .9, f, 92); vc.add(t + 2, .9, f + 12, 84); vc.add(t + 3, .9, r + 12, 76)
B.drums(kit, range(32), ltom='x.....x.x.......', htom='....x.....x.x.o.', rim='x.oox.oox.oox.oo'); B.drums(kit, [7, 15, 23, 31], htom='x..x..x.x.x.xxxx'); B.drums(kit, [0, 8, 16, 24], crash='x...............'); B.drums(bell, range(32), tamb='x.......x.......', shaker='....o.......o...')
fd = B.part('fd', 'muse:vn1#Violin 1 Solo', -20.5, final=True, send=.15, pan=.2, width=.35); hn = B.part('hn', 'muse:hn', -24, final=True, send=.2, width=.4); fk = B.part('fk', 'kit:jungle', -26, final=True, send=.1); fb = B.part('fb', 'kit:xmas', -26, final=True, send=.1)
B.tune(fd, 0, M)
for t, d, sym in B.chords: r = B.bass_root(sym, 45); hn.add(t, d * .95, r + (12 if r < 50 else 0), 90)
B.drums(fk, range(32), clap='....x.......x...'); B.drums(fb, range(32), tamb='x...x...x...x...', shaker='..o...o...o...o.')
if __name__ == '__main__': B.finish(lead=('fl', 'picc'))
