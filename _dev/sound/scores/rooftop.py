"""Rooftops at night: synthwave in F# minor, 4/4, 104 bpm, 28 bars (64.615385 s). Original material; Surge XT's own patches.
A (0-7) the tune enters late in every other bar, like someone humming; B (8-15) it opens up; A again; four bars of afterglow.
Final lap: synth brass answers, claps and a running sixteenth hat."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc = 'F#m D A E F#m D A C#'.split(), 'Bm D F#m E Bm D E C#'.split()
B = Band('rooftop', 104, 28, Ac + Bc + Ac + 'F#m D Bm C#'.split(), target=-17.1, scale={6, 8, 9, 11, 1, 2, 4, 5})
A = ["r:1 C#5:1 F#5:1.5 E5:.5", "D5:1.5 C#5:.5 A4:2", "r:1 C#5:1 E5:1.5 D5:.5", "B4:3 r:1", "r:1 C#5:1 F#5:1 G#5:1", "A5:1.5 F#5:.5 D5:2", "C#5:1.5 E5:.5 A4:1 C#5:1", "B4:1 G#4:1 F4:2"]
T = ["D5:1 F#5:1 B4:2", "A4:.5 D5:.5 F#5:1 E5:1 D5:1", "C#5:3 A4:1", "B4:1.5 G#4:.5 E4:2", "D5:1 F#5:1 A5:1.5 G#5:.5", "F#5:2 E5:.5 D5:.5 A4:1", "B4:1 E5:1 G#5:1 E5:1", "F5:1.5 G#5:.5 C#5:2"]
O = ["r:1 C#5:1 F#5:1.5 E5:.5", "D5:1.5 F#5:.5 A5:2", "F#5:1.5 D5:.5 B4:1 D5:1", "C#5:1 F5:1 G#5:1 C#5:1"]
lead = B.part('lead', 'surge:Leads/Sharpish', -19.5, send=.4, width=.6); warm = B.part('warm', 'surge:Leads/Later', -24, send=.35)
pad = B.part('pad', 'surge:Pads/MKS-70 Warm Pad', -25, send=.2, width=.6); arp = B.part('arp', 'surge:Plucks/Nice Pluck 3', -25, send=.35, pan=.3, width=.6)
bass = B.part('bass', 'surge:Basses/Static 2', -22, send=.02); kit = B.part('kit', 'kit:wave', -21.5, send=.12)
for P in (lead, warm): B.tune(P, 0, A + T + A + O, legato=.97)
B.pad(pad, 61, 4, 80); B.arp(arp, 69, step=.25, shape='updown', n=3, vel=80)
B.bassline(bass, 42, 'root8', 96)
B.drums(kit, range(28), kick='x.....x...x.....', snare='....x.......x...', hat='x.o.x.o.x.o.x.o.'); B.drums(kit, [7, 15, 23], htom='..........xx....', mtom='............xx..', ltom='..............xx'); B.drums(kit, [0, 8, 16, 24], crash='x...............')
br = B.part('br', 'surge:Polysynths/Super Jupiter', -23, final=True, send=.25, pan=-.2, width=.6)
B.comp_(br, 'x..x..x...x.....', 66, 3, 92, only=lambda b: b % 2 == 1 or b >= 24); B.comp_(br, 'x.......x.......', 66, 3, 84, only=lambda b: b % 2 == 0 and b < 24)
fk = B.part('fk', 'kit:wave', -27, final=True); B.drums(fk, range(28), shaker='xoxoxoxoxoxoxoxo', clap='....x.......x...', ohat='..x...x...x...x.')
if __name__ == '__main__': B.finish(lead=('lead', 'warm'))
