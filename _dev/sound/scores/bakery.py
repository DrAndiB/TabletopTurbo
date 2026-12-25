"""The bakery before dawn: a musette waltz in F major, 3/4, 150 bpm, 48 bars (57.6 s). Original material.
A A (0-15) the tune climbs the chord and comes down in turns, B B (16-31) goes to D minor, A (32-39), C (40-47) a run home.
Accordion (MuseScore basic set) over harp, nylon guitar and plucked basses. Final lap: clarinet in thirds, glockenspiel, sleigh bells."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

A1, A2 = 'F F C7 C7 C7 C7 F F'.split(), 'F F C7 C7 Bb F C7 F'.split(); B1, B2, Cc = 'Dm Dm A7 A7 Gm C7 F A7'.split(), 'Dm Dm Gm Gm Bb F G7 C7'.split(), 'Bb Bb F F C7 C7 F F'.split()
B = Band('bakery', 150, 48, A1 + A2 + B1 + B2 + A1 + Cc, meter=3, target=-15.5, scale={5, 7, 9, 10, 0, 2, 4, 6, 8, 1, 11}); B.flats = True
A = ["A4:.5 C5:.5 F5:1 A5:1", "G5:.5 F5:.5 E5:.5 F5:.5 C5:1", "Bb4:.5 C5:.5 E5:1 G5:1", "F5:.5 E5:.5 D5:.5 E5:.5 C5:1"]
P = A + ["E5:.5 G5:.5 Bb5:1 G5:1", "A5:.5 G5:.5 F#5:.5 G5:.5 E5:1", "F5:1 A5:.5 G5:.5 F5:1", "C5:2 r:1"]; Q = A + ["D5:.5 F5:.5 Bb5:1 F5:1", "C5:.5 F5:.5 A5:1 F5:1", "G5:.5 F5:.5 E5:.5 D5:.5 C5:.5 E5:.5", "F5:2 r:1"]
R = ["A5:1.5 G#5:.5 A5:1", "F5:1 D5:2", "G5:1.5 F#5:.5 G5:1", "E5:1 C#5:2", "Bb4:.5 D5:.5 G5:1 Bb5:1", "Bb5:.5 A5:.5 G5:.5 F5:.5 E5:1", "F5:.5 A5:.5 C6:1 A5:1", "G5:.5 E5:.5 C#5:.5 E5:.5 A4:1"]
S = ["A5:1.5 G#5:.5 A5:1", "D6:1 A5:2", "Bb5:1.5 A5:.5 Bb5:1", "G5:1 D5:2", "F5:.5 D5:.5 F5:.5 Bb5:.5 D6:1", "C6:.5 A5:.5 F5:.5 A5:.5 C6:1", "B5:.5 G5:.5 D5:.5 F5:.5 B4:1", "C5:1 D5:.5 E5:.5 G5:1"]
Z = ["D5:.5 F5:.5 Bb5:.5 F5:.5 D6:1", "C6:.5 Bb5:.5 F5:.5 D5:.5 Bb4:1", "C5:.5 F5:.5 A5:.5 F5:.5 C6:1", "Bb5:.5 A5:.5 F5:.5 C5:.5 A4:1", "E5:.5 G5:.5 C6:.5 Bb5:.5 G5:.5 E5:.5", "D5:.5 E5:.5 F5:.5 G5:.5 Bb5:1", "A5:1' C6:1' A5:1'", "F5:1 r:2"]
M = P + Q + R + S + P + Z
lead = B.part('lead', 'basic:acc', -18.5, send=.15, width=.5); vn = B.part('vn', 'muse:vn1#Violin 1 Solo', -22.5, send=.2, pan=.2, width=.4); harp = B.part('harp', 'muse:hp#Harp', -22, send=.2, pan=-.3, width=.5); gtr = B.part('gtr', 'muse:nylon#Acoustic Nylon', -23, send=.08, pan=.3, width=.5)
bass = B.part('bass', 'muse:cb:pizz.', -20.5, send=.05, width=.4); vc = B.part('vc', 'muse:vc:pizz.', -23, send=.05, width=.4); kit = B.part('kit', 'kit:xmas', -25, send=.1, width=.6)
B.tune(lead, 0, M); B.tune(vn, 16, R + S); vn.ride = [(16, 32, 1)]
B.arp(harp, 62, step=.5, shape='updown', n=4, vel=80); B.comp_(gtr, '....x...x...', 60, 3, 84, length=.5)
for b in range(48):
    r = B.bass_root(B.chord_at(b * 3), 40); f = r + 7 if r < 45 else r - 5; q = r if b % 2 == 0 or B.chord_at(b * 3) != B.chord_at(b * 3 - 3) else f; bass.add(b * 3, .95, q, 100); vc.add(b * 3, .9, q + 12, 86)
B.drums(kit, range(48), kick='x...........', snare='....o...o...', hat='x...x...x...'); B.drums(kit, [15, 31, 47], snare='x...x.x.x.xx'); B.drums(kit, [0, 16, 32], crash='x...........'); B.drums(kit, range(0, 48, 4), ohat='x...........')
cl = B.part('cl', 'muse:cl', -21, final=True, send=.15, pan=-.2, width=.4); glk = B.part('glk', 'muse:glk', -25, final=True, send=.2, pan=.25, width=.5); fk = B.part('fk', 'kit:xmas', -26, final=True, send=.1)
B.under(lead, cl, 3, -4); B.tune(glk, 0, M, shift=12); B.drums(fk, range(48), tamb='x...x...x...', shaker='..o...o...o.')
if __name__ == '__main__': B.finish(lead=('lead', 'vn'))
