"""The night shift on the airfield: a trance in A minor, 4/4, 128 bpm, 32 bars (60.0 s). Original material; Surge XT's own patches.
A (0-7) a three-three-two call over running sixteenths, B (8-15) long lights on the runway, A, C (24-31) lower, then the climb on E.
Final lap: string machine, open hats, a harmony, sleigh bells (VCSL, CC0)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc, Cc = 'Am F C G Am F G Am'.split(), 'F G Em Am F G C E'.split(), 'Dm Am F C Dm Am E Am'.split()
B = Band('findel', 128, 32, Ac + Bc + Ac + Cc, target=-17, scale={9, 11, 0, 2, 4, 5, 7, 8})
A = ["A4:.75 C5:.75 E5:1 D5:.5 C5:1", "A4:.75 C5:.75 F5:1 E5:.5 C5:1", "G4:.75 C5:.75 E5:1 G5:1.5", "D5:.75 B4:.75 G4:2.5", "A4:.75 C5:.75 E5:1 A5:.5 G5:1", "F5:.75 E5:.75 C5:1 A4:1.5", "B4:.75 D5:.75 G5:1 F5:.5 D5:1", "E5:1 C5:1 A4:2"]
T = ["C5:1 F5:1 A5:1.5 G5:.5", "G5:1 D5:1 B4:2", "B4:1 E5:1 G5:1 E5:1", "C5:1 E5:1 A5:2", "A5:1.5 G5:.5 F5:1 C5:1", "B4:1 D5:1 G5:2", "E5:1.5 G5:.5 C5:2", "B4:1 E5:1 G#5:1 B5:1"]
C = ["D5:.75 F5:.75 A5:1 G5:.5 F5:1", "E5:.75 C5:.75 A4:2.5", "C5:.75 F5:.75 A5:1 G5:.5 F5:1", "G5:.75 E5:.75 C5:2.5", "A5:.75 F5:.75 D5:1 F5:.5 A5:1", "E5:.75 A5:.75 C6:2.5", "B5:.75 G#5:.75 E5:1 B4:1.5", "A4:3 r:1"]
M = A + T + A + C; low = lambda b: b >= 24
lead = B.part('lead', 'surge:Leads/Smoothy Hollow', -19, send=.35, width=.6); body = B.part('body', 'surge:Leads/Sine Lead', -23.5, send=.3); arp = B.part('arp', 'surge:Plucks/Nice Pluck 1', -24, send=.3, pan=-.25, width=.7); bell = B.part('bell', 'surge:Plucks/Diamonds', -27, send=.4, pan=.3, width=.6)
pad = B.part('pad', 'surge:Pads/Winter Warmer', -26, send=.2, width=.6); bass = B.part('bass', 'surge:Basses/Saw Lo-Fi', -21.5, send=.02); kit = B.part('kit', 'kit:club', -21, send=.05)
for P in (lead, body): B.tune(P, 0, M)
B.arp(arp, 66, step=.25, shape='updown', n=4, vel=80); B.arp(bell, 81, step=1, shape='down', n=3, vel=76, only=lambda b: 8 <= b < 16 or low(b)); B.pad(pad, 62, 4, 78)
for t, d, sym in B.chords:
    r = B.bass_root(sym, 33)
    for i in range(int(d * 2)): bass.add(t + i / 2 + .25, .22, r + (12 if i % 4 == 3 else 0), 98)
B.drums(kit, range(28), kick='x...x...x...x...', clap='....x.......x...', hat='o.oxo.oxo.oxo.ox'); B.drums(kit, range(8, 28), ohat='..x...x...x...x.'); B.drums(kit, [28, 29], kick='x...x...x...x...', hat='o.o.o.o.o.o.o.o.'); B.drums(kit, [30], kick='x...x...x...x...', snare='x...x...x.x.x.x.'); B.drums(kit, [31], kick='x.......x.......', ltom='............x...', mtom='.............x..', htom='..............xx'); B.drums(kit, [0, 8, 16, 24], crash='x...............')
strg = B.part('strg', 'surge:Polysynths/Juno-60 Strings', -23, final=True, send=.2, width=.6); harm = B.part('harm', 'surge:Leads/Classic Lead 2', -24.5, final=True, send=.25, pan=.2); fk = B.part('fk', 'kit:club', -29, final=True); fb = B.part('fb', 'kit:xmas', -26, final=True, send=.1)
B.pad(strg, 74, 3, 88); B.under(lead, harm, 3, -6); B.drums(fk, range(32), shaker='xoxoxoxoxoxoxoxo', rim='...x..x....x..x.'); B.drums(fb, range(32), tamb='x...x...x...x...', shaker='..o...o...o...o.')
if __name__ == '__main__': B.finish(lead=('lead', 'body'))
