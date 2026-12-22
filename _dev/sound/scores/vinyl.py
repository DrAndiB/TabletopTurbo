"""The record player: a club track in A minor, 4/4, 124 bpm, 32 bars (61.935484 s), bars locked to the game clock (the
speakers and faders on the table keep this beat). Original material; Surge XT's own patches.
A (0-7) a clipped riff that never lands on the beat you expect; B (8-15) long filtered notes; A; C (24-31) stabs and a build.
Final lap: brass stabs, cowbell, a second riff voice an octave down."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc = 'Am Am F G Am Am F E'.split(), 'Dm Am F G Dm Am E E'.split()
B = Band('vinyl', 124, 32, Ac + Bc + Ac + 'Am F Dm E Am F Dm E'.split(), target=-17.3, scale={9, 11, 0, 2, 4, 5, 7, 8})
A = ["A4:.5 r:.25 C5:.25 r:.5 E5:.5 r:.5 D5:.25 C5:.25 D5:.5 r:.5", "C5:.5 r:.25 A4:.25 r:.5 G4:.5 A4:1 r:1", "A4:.5 r:.25 C5:.25 r:.5 F5:.5 r:.5 E5:.25 C5:.25 E5:.5 r:.5", "D5:.5 r:.25 B4:.25 r:.5 G4:.5 B4:1 r:1",
     "A4:.5 r:.25 C5:.25 r:.5 E5:.5 r:.5 D5:.25 C5:.25 D5:.5 r:.5", "C5:.5 r:.25 E5:.25 r:.5 G5:.5 E5:1 r:1", "A5:.5 r:.25 G5:.25 r:.5 F5:.5 r:.5 E5:.25 C5:.25 A4:.5 r:.5", "G#4:.5 r:.25 B4:.25 r:.5 E5:.5 B4:1 r:1"]
T = ["F5:1.5 E5:.5 D5:2", "E5:1.5 D5:.5 C5:2", "C5:1 D5:1 F5:1 A5:1", "G5:1.5 F5:.5 D5:2", "F5:1.5 E5:.5 D5:1 A4:1", "C5:1.5 B4:.5 A4:2", "G#4:1 B4:1 D5:1 F5:1", "E5:3 r:1"]
C = ["r:2.5 E5:.25 D5:.25 C5:.5 A4:.5", "r:2.5 F5:.25 E5:.25 C5:.5 A4:.5", "r:2.5 A5:.25 F5:.25 D5:.5 F5:.5", "r:2.5 G#5:.25 E5:.25 B4:.5 E5:.5", "A4:.5 C5:.5 E5:.5 A5:.5 r:2", "A4:.5 C5:.5 F5:.5 A5:.5 r:2", "A4:.5 D5:.5 F5:.5 A5:.5 F5:.5 D5:.5 A4:1", "G#4:.5 B4:.5 E5:.5 G#5:.5 E5:1 r:1"]
lead = B.part('lead', 'surge:Leads/Classic Lead 1', -20, send=.3, width=.6); top = B.part('top', 'surge:Leads/Fluff', -26, send=.35)
stab = B.part('stab', 'surge:Polysynths/Smooth Stabs', -24, send=.3, pan=-.25, width=.6); pad = B.part('pad', 'surge:Pads/Well', -28, send=.2, width=.6)
bass = B.part('bass', 'surge:Basses/Metal Square', -21.5, send=.02); kit = B.part('kit', 'kit:club', -20.5, send=.05)
lead.ride = [(0, 8, 1.5), (16, 24, 1.5), (24, 28, 3.5), (28, 32, 2)]
for P in (lead, top): B.tune(P, 0, A + T + A + C)
B.comp_(stab, '..x...x...x...x.', 64, 3, 84, length=.3, only=lambda b: b < 24); B.comp_(stab, 'x..x..x...x..x..', 66, 3, 96, length=.35, only=lambda b: b >= 24); B.pad(pad, 60, 4, 76, only=lambda b: 8 <= b < 16 or b >= 24)
for t, d, sym in B.chords:
    r = B.bass_root(sym, 33)
    for i in range(int(d * 2)): bass.add(t + i / 2 + (.25 if i % 2 == 0 else 0), .3, r + (12 if i % 4 == 3 else 0), 100 if i % 2 else 88)
B.drums(kit, range(32), kick='x...x...x...x...', clap='....x.......x...', hat='o.x.o.x.o.x.o.x.'); B.drums(kit, range(8, 28), ohat='..x...x...x...x.'); B.drums(kit, [30], snare='x...x...x...x...'); B.drums(kit, [31], snare='x.x.x.x.xxxxxxxx'); B.drums(kit, [0, 8, 16, 24], crash='x...............'); B.drums(kit, range(32), rim='...x..x....x..x.')
br = B.part('br', 'surge:Polysynths/Super Jupiter', -23, final=True, send=.2, pan=.2, width=.6); low = B.part('low', 'surge:Leads/Rundfunk Funk', -24, final=True, send=.25); fk = B.part('fk', 'kit:club', -27, final=True)
B.comp_(br, 'x.....x.........', 68, 3, 100, length=.45); B.tune(low, 0, A + T + A + C, shift=-12); B.drums(fk, range(32), cow='x..x..x..x..x.x.', shaker='xoxoxoxoxoxoxoxo', ohat='..x...x...x...x.')
if __name__ == '__main__': B.finish(lead=('lead', 'top'))
