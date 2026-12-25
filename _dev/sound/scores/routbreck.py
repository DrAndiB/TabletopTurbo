"""The red bridge at night: a night drive in D minor, 4/4, 120 bpm, 32 bars (64.0 s). Original material.
A (0-7) an alto saxophone comes in late over a pulsing bass, B (8-15) climbs from G minor to A, A, C (24-31) opens on F.
Real sax and clean guitar (Muse Sounds), Surge XT bass, pads and drums. Final lap: brass synth, tambourine, glockenspiel."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc, Cc = 'Dm Bb F C Dm Bb C Dm'.split(), 'Gm Dm Bb A Gm Dm A A7'.split(), 'F C Dm Bb F C A Dm'.split()
B = Band('routbreck', 120, 32, Ac + Bc + Ac + Cc, target=-17, scale={2, 4, 5, 7, 9, 10, 0, 1}); B.flats = True
A = ["r:.5 A4:.5 D5:1.5 E5:.5 F5:1", "F5:.5 E5:.5 D5:1 Bb4:2", "r:.5 A4:.5 C5:1.5 D5:.5 F5:1", "E5:.5 D5:.5 C5:1 G4:2", "r:.5 A4:.5 D5:1.5 F5:.5 A5:1", "G5:.5 F5:.5 D5:1 F5:2", "E5:1.5 F5:.5 G5:1 E5:1", "D5:3 r:1"]
T = ["Bb4:1 D5:1 G5:1.5 F5:.5", "F5:1 E5:.5 D5:.5 A4:2", "D5:1 F5:1 G5:1.5 F5:.5", "A5:1 G5:.5 E5:.5 C#5:2", "G5:1 F5:.5 D5:.5 Bb4:1 D5:1", "A4:1 D5:1 F5:2", "E5:1.5 C#5:.5 A4:1 C#5:1", "E5:.5 G5:.5 A5:1 C#5:1 E5:1"]
C = ["A5:1.5 G5:.5 F5:1 C5:1", "G5:1.5 F5:.5 E5:1 C5:1", "F5:1.5 E5:.5 D5:1 A4:1", "D5:1 F5:1 Bb4:2", "C5:.5 F5:.5 A5:1 G5:1.5 F5:.5", "G5:1 E5:1 C5:2", "C#5:1 E5:1 G5:1 E5:1", "D5:2 r:2"]
lead = B.part('lead', 'muse:cl#Alto Saxophone', -18.5, send=.35, width=.4); gtr = B.part('gtr', 'muse:egtr#Electric SC - Clean', -23, send=.25, pan=-.3, width=.5); pad = B.part('pad', 'surge:Pads/MKS-70 Warm Pad', -25, send=.2, width=.6); arp = B.part('arp', 'surge:Plucks/VHS Soundtrack', -25.5, send=.3, pan=.3, width=.6)
bass = B.part('bass', 'surge:Basses/Static 1', -21, send=.02); kit = B.part('kit', 'kit:wave', -21, send=.1)
B.tune(lead, 0, A + T + A + C, legato=.98); B.arp(gtr, 64, step=.5, shape='alberti', n=4, vel=84); B.pad(pad, 60, 4, 78); B.arp(arp, 74, step=.25, shape='updown', n=3, vel=74, only=lambda b: b >= 8)
for t, d, sym in B.chords:
    r = B.bass_root(sym, 38)
    for i in range(int(d * 2)): bass.add(t + i / 2, .42, r + (12 if i % 2 else 0), 98 if i % 2 == 0 else 86)
B.drums(kit, range(32), kick='x...x...x...x...', snare='....x.......x...', hat='x.o.x.o.x.o.x.ox'); B.drums(kit, [7, 15, 23, 31], htom='..........xx....', mtom='............xx..', ltom='..............xx'); B.drums(kit, [0, 8, 16, 24], crash='x...............')
br = B.part('br', 'surge:Polysynths/Super Jupiter', -23, final=True, send=.25, pan=.2, width=.6); glk = B.part('glk', 'muse:glk', -25, final=True, send=.25, pan=-.2, width=.5); fk = B.part('fk', 'kit:wave', -28, final=True); fb = B.part('fb', 'kit:xmas', -26, final=True, send=.1)
B.comp_(br, 'x..x..x.........', 67, 3, 92, length=.4); B.arp(glk, 86, step=.5, shape='down', n=3, vel=80); B.drums(fk, range(32), clap='....x.......x...', shaker='xoxoxoxoxoxoxoxo'); B.drums(fb, range(32), tamb='..x...x...x...x.')
if __name__ == '__main__': B.finish(lead=('lead',))
