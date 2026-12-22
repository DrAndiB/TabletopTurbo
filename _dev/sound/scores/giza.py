"""The sandpit: a bright, bouncy maqsum in D hijaz, 4/4, 120 bpm, 28 bars (56.0 s). Original material.
A lute (VCSL strumstick) has the tune, a zither (VCSL dan tranh) the off-beats in the qanun's place, real darbuka and
tambourine (all CC0), plucked bass from Muse Strings. Final lap: a recorder for the ney doubles the tune, hand claps."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from band import *

Ac, Bc = 'D D Eb D Gm Cm Eb D'.split(), ['Gm', 'Gm', 'Cm', 'D', 'Gm', 'Eb', 'Cm D', 'D']
B = Band('giza', 120, 28, Ac + Bc + Ac + 'Gm Eb Cm D'.split(), target=-15.1, scale={2, 3, 6, 7, 9, 10, 0}); B.flats = True
A = ["D5:.5 Eb5:.25 D5:.25 C5:.5 Bb4:.5 A4:1 F#4:.5 A4:.5", "Bb4:.5 A4:.5 G4:.5 F#4:.5 D4:1 r:.5 A4:.5", "G4:.5 Bb4:.25 A4:.25 G4:.5 Bb4:.5 Eb5:1 D5:.5 C5:.5", "D5:1.5 C5:.25 Bb4:.25 A4:1 r:1",
     "D5:.5 Eb5:.25 D5:.25 C5:.5 D5:.5 G5:1 F#5:.5 D5:.5", "Eb5:.5 D5:.5 C5:.5 Bb4:.5 C5:1 Eb5:1", "Bb4:.5 C5:.25 Bb4:.25 G4:.5 Bb4:.5 Eb5:.5 D5:.5 C5:.5 Bb4:.5", "A4:.5 F#4:.5 Eb4:.5 F#4:.5 D4:1 r:1"]
T = ["r:.5 G4:.5 Bb4:.5 D5:.5 G5:1.5 F#5:.5", "Eb5:.5 D5:.5 C5:.5 Bb4:.5 D5:1.5 r:.5", "r:.5 C5:.5 Eb5:.5 G5:.5 F#5:.5 Eb5:.5 C5:1", "D5:.5 Eb5:.5 F#5:.5 Eb5:.5 D5:2",
     "G5:.5 F#5:.25 G5:.25 D5:.5 Bb4:.5 G4:1 Bb4:1", "Eb5:1 G5:.5 Eb5:.5 Bb4:1 G4:1", "C5:.5 Eb5:.5 D5:.5 C5:.5 A4:.5 C5:.5 Bb4:.5 A4:.5", "F#4:.5 G4:.5 A4:.5 C5:.5 D5:1 r:1"]
G = ["D5:.5 G5:.5 F#5:.5 D5:.5 Bb4:1 G4:1", "Bb4:.5 Eb5:.5 D5:.5 Bb4:.5 G4:1 Bb4:1", "C5:.5 Eb5:.5 D5:.5 C5:.5 Bb4:.5 C5:.5 G4:1", "A4:.5 Bb4:.5 C5:.5 Eb5:.5 D5:.5 C5:.5 Bb4:.5 A4:.5"]
lead = B.part('lead', OUD, -16.8, send=.15, width=.4); qan = B.part('qanun', QANUN, -23, send=.25, pan=.3, width=.5); low = B.part('low', OUD, -26, send=.1, pan=-.3, width=.4)
bass = B.part('bass', 'muse:cb:pizz.', -22, send=.05, width=.4); kit = B.part('kit', 'kit:darb', -20.5, send=.12, width=.7)
B.tune(lead, 0, A + T + A + G); B.comp_(qan, '..x...x...x...x.', 70, 3, 88); B.comp_(low, 'x..x..x.x..x..x.', 55, 2, 84)
for t, d, sym in B.chords:
    r = B.bass_root(sym, 38); bass.add(t, .9, r, 96)
    if d >= 4: bass.add(t + 1.5, .45, r, 80); bass.add(t + 2, .9, r + 7 if r < 43 else r - 5, 90); bass.add(t + 3, .9, r, 84)
B.drums(kit, range(28), kick='x.......x.......', snare='..x...x.....x...', rim='....o.....oo..oo', tamb='....x.......x...'); B.drums(kit, [7, 15, 23, 27], mtom='........x.x.x.x.'); B.drums(kit, [0, 8, 16, 24], crash='x...............')
ney = B.part('ney', 'vcsl:Baroque Alto Recorder|SusVib', -21, final=True, send=.3, pan=-.2, width=.4); fk = B.part('fk', 'kit:darb', -25, final=True, send=.1); q2 = B.part('q2', QANUN, -25, final=True, send=.25, pan=.35, width=.5)
B.tune(ney, 0, A + T + A + G); B.arp(q2, 74, step=.5, shape='updown', n=4, vel=80); B.drums(fk, range(28), clap='....x..x....x...', shaker='x.xxx.xxx.xxx.xx', ltom='x.......x.......')
if __name__ == '__main__': B.finish(lead=('lead',))
