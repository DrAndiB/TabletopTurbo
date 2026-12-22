"""The dinosaurs: a stomping jungle march in A dorian, 4/4, 116 bpm, 28 bars (57.931034 s). Original material.
Marimba tune with a hole on the beat where the feet land, xylophone chatter, tuba and bassoon, congas and log drums.
Final lap: flutes on top, horns. Muse Sounds and VCSL (CC0)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from band import *

Ac, Bc = 'Am Am D Am G D Em Am'.split(), 'C G D Am C G Em Em'.split()
B = Band('dino', 116, 28, Ac + Bc + Ac + 'C G D Em'.split(), target=-16.8, scale={9, 11, 0, 2, 4, 6, 7})
A = ["A4:.5 C5:.5 r:.5 A4:.5 E5:1 D5:.5 C5:.5", "A4:.5 C5:.5 r:.5 A4:.5 G4:1 E4:1", "D5:.5 F#5:.5 r:.5 D5:.5 A5:1 F#5:.5 D5:.5", "E5:.5 C5:.5 r:.5 C5:.5 A4:1 r:1", "B4:.5 D5:.5 r:.5 B4:.5 G5:1 D5:.5 B4:.5", "A4:.5 D5:.5 r:.5 F#5:.5 A5:1 F#5:1", "G5:.5 E5:.5 r:.5 B4:.5 G4:.5 B4:.5 E5:1", "C5:.5 B4:.5 A4:.5 E4:.5 A4:1 r:1"]
T = ["E5:1 G5:.5 E5:.5 C5:1 E5:1", "D5:1 B4:.5 D5:.5 G4:2", "F#5:1 A5:.5 F#5:.5 D5:1 F#5:1", "E5:1.5 C5:.5 A4:2", "G5:1 E5:.5 G5:.5 C5:1 E5:1", "D5:.5 G5:.5 D5:.5 B4:.5 G4:1 B4:1", "E5:.5 r:.5 E5:.5 r:.5 G5:.5 F#5:.5 E5:1", "B4:.5 r:.5 B4:.5 r:.5 E5:1 r:1"]
G = ["G5:.5 E5:.5 r:.5 C5:.5 E5:1 G5:1", "D5:.5 B4:.5 r:.5 G4:.5 B4:1 D5:1", "F#5:.5 D5:.5 r:.5 A4:.5 D5:1 F#5:1", "E5:.5 B4:.5 E5:.5 G5:.5 B4:1 E5:1"]
lead = B.part('lead', 'muse:mar', -18.5, send=.12, width=.4); dbl = B.part('dbl', 'muse:cl', -23, send=.15, width=.4); xy = B.part('xy', 'muse:xyl', -26, send=.15, pan=.35, width=.4)
tuba = B.part('tuba', 'muse:tba', -21, send=.05, width=.4); bn = B.part('bn', 'muse:bn', -23, send=.08, pan=-.25, width=.4); kit = B.part('kit', 'kit:jungle', -19.5, send=.12, width=.7)
B.tune((lead, dbl), 0, A + T + A + G); B.comp_(xy, '..x...x...x...x.', 77, 2, 84, length=.25)
for b in range(28):
    r = B.bass_root(B.chord_at(b * 4), 33); r += 12 if r < 38 else 0; f = r + 7 if r < 43 else r - 5
    for t, m, v in ((0, r, 104), (1, f, 88), (2, r, 100), (3, f, 88)): tuba.add(b * 4 + t, .5, m, v); bn.add(b * 4 + t, .5, m + 12, v - 6, ['staccato'])
B.drums(kit, range(28), kick='x.......x.......', ltom='x.......x.......', mtom='....x.....x.....', snare='......x.....x.xo', rim='x..x..x...x.x...', shaker='o.x.o.x.o.x.o.x.'); B.drums(kit, [7, 15, 23, 27], htom='x.x.xx..x.x.xx..'); B.drums(kit, [0, 8, 16, 24], crash='x...............')
fl = B.part('fl', 'muse:fl', -21.5, final=True, send=.2, pan=-.2, width=.4); hn = B.part('hn', 'muse:hn', -22.5, final=True, send=.2, width=.4); fk = B.part('fk', 'kit:jungle', -25, final=True, send=.1)
B.tune(fl, 0, A + T + A + G, shift=12)
for t, d, sym in B.chords: v = voicing(sym, 60, 3); hn.add(t, 1.9, v[2], 96, ['accent']); hn.add(t + 2, 1.9, v[1], 90)
B.drums(fk, range(28), htom='x..x..x..x..x.x.', clap='....x.......x...', shaker='xoxoxoxoxoxoxoxo')
if __name__ == '__main__': B.finish(lead=('lead', 'dbl'))
