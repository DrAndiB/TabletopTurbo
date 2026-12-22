"""The castle: a courtly dance in D dorian, 4/4, 126 bpm, 32 bars (60.952381 s). Original material.
Lute and recorder take the tune in turns, a French harpsichord runs beneath, plucked basses, frame drum and tambourine
(VCSL, CC0; Muse Sounds). A B A C. Final lap: trumpets and horns with fanfares, field drum."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from band import *

Ac, Bc, Cc = ['Dm', 'C', 'Dm', 'Am', 'Dm', 'C', 'F C', 'Dm'], 'F C Dm Am F C G A'.split(), ['G', 'Dm', 'C', 'Dm', 'G', 'Dm', 'C A', 'Dm']
B = Band('castle', 126, 32, Ac + Bc + Ac + Cc, target=-15.0, scale={2, 4, 5, 7, 9, 11, 0})
A = ["D5:1 F5:.5 E5:.5 D5:1 A4:1", "E5:1 G5:.5 F5:.5 E5:1 C5:1", "D5:.5 E5:.5 F5:.5 G5:.5 A5:1 F5:1", "E5:1.5 D5:.5 C5:.5 B4:.5 A4:1", "D5:1 F5:.5 E5:.5 D5:1 A4:1", "G5:.5 F5:.5 E5:.5 D5:.5 C5:1 E5:1", "F5:.5 A5:.5 G5:.5 F5:.5 E5:.5 D5:.5 C5:1", "D5:1.5 A4:.5 D5:1 r:1"]
T = ["C5:1 F5:1 A5:1 G5:.5 F5:.5", "E5:1 G5:1 C5:2", "D5:1 F5:1 A5:1 F5:1", "E5:1.5 D5:.5 C5:1 A4:1", "A5:1 F5:.5 G5:.5 A5:1 C5:1", "G5:1 E5:.5 F5:.5 G5:1 C5:1", "B4:.5 D5:.5 G5:1 F5:.5 D5:.5 B4:1", "C#5:1 E5:1 A4:1 r:1"]
C = ["D5:.5 B4:.5 D5:.5 G5:.5 D5:1 B4:1", "F5:.5 D5:.5 F5:.5 A5:.5 F5:1 D5:1", "E5:.5 C5:.5 E5:.5 G5:.5 E5:1 C5:1", "D5:1 A4:1 D5:1 r:1", "G5:.5 F5:.5 D5:.5 B4:.5 G4:1 B4:1", "A5:.5 G5:.5 F5:.5 D5:.5 A4:1 D5:1", "C5:.5 E5:.5 G5:.5 E5:.5 C#5:.5 E5:.5 A4:1", "D5:1 F5:.5 E5:.5 D5:1 r:1"]
lead = B.part('lead', OUD, -19.3, send=.2, width=.4); rec = B.part('rec', 'vcsl:Baroque Alto Recorder|_Sus_', -22.5, send=.3, width=.4); hpd = B.part('hpd', 'vcsl:Harpsichord, French|Normal', -23, send=.2, pan=.3, width=.5)
bass = B.part('bass', 'muse:cb:pizz.', -22, send=.05, width=.4); vc = B.part('vc', 'muse:vc:pizz.', -23, send=.08, pan=-.2, width=.4); kit = B.part('kit', 'kit:darb', -21.5, send=.2, width=.7)
rec.ride = [(8, 16, -3)]; lead.ride = [(8, 16, -2)]; B.tune(lead, 0, A); B.tune(rec, 8, T); B.tune((lead, rec), 16, A); B.tune(lead, 24, C); B.tune(rec, 28, C[4:]); B.tune(lead, 8, T, vel=70)
B.arp(hpd, 64, step=.5, shape='updown', n=4, vel=84)
for t, d, sym in B.chords:
    r = B.bass_root(sym, 38); bass.add(t, .9, r, 94); vc.add(t, .9, r + 12, 88)
    if d >= 4: bass.add(t + 2, .9, r + 7 if r < 43 else r - 5, 88); vc.add(t + 2, .9, r + 7, 84); vc.add(t + 3, .9, r + 12, 76)
B.drums(kit, range(32), ltom='x.......x.......', htom='......x.....x...', tamb='....x.o.....x.o.'); B.drums(kit, [7, 15, 23, 31], htom='....x...x.x...xx'); B.drums(kit, [0, 8, 16, 24], crash='x...............')
tp = B.part('tp', 'muse:tpt', -21, final=True, send=.2, pan=.15, width=.4); hn = B.part('hn', 'muse:hn', -23, final=True, send=.2, pan=-.15, width=.4); fk = B.part('fk', 'muse:sd', -28, final=True, send=.1, width=.5)
F1 = "r:2 D5:.5' D5:.5' A4:1'"
B.tune(tp, 0, [F1, "r:4", F1, "r:4", F1, "r:4", "r:4", "D5:1.5 A4:.5 D5:1 r:1", "C5:2 F5:2", "E5:2 C5:2", "D5:2 A4:2", "C5:2 A4:2", "A4:2 F5:2", "E5:2 C5:2", "D5:2 B4:2", "C#5:.5' C#5:.5' E5:.5' E5:.5' A4:1 r:1"] + A + C)
for t, d, sym in B.chords: v = voicing(sym, 60, 3); hn.add(t, d * .9, v[1], 92)
for b in range(32):
    for t in ((0, 1, 1.5, 2, 3, 3.5) if b % 4 < 3 else (0, .5, 1, 1.5, 2, 2.25, 2.5, 2.75, 3, 3.5)): fk.add(b * 4 + t, .2, 60, 96 if t in (0, 2) else 80)
if __name__ == '__main__': B.finish(lead=('lead', 'rec'))
