"""The mountain pass: a fast synth anthem in B minor, 4/4, 150 bpm, 40 bars (64.0 s). Original material; Surge XT's own patches.
A (0-7) the pushed three-three-two hook, B (8-15) the anthem in long notes, C (16-23) a breather that climbs back to F#,
then A and B again. Final lap: strings, a harmony under the tune, open hats and tambourine-like shaker."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc, Cc = 'Bm G A F#m Bm G A F#'.split(), 'G A Bm Bm G A F# F#'.split(), ['Em', 'F#m', 'G', 'A', 'Em', 'F#m', 'G A', 'F#']
B = Band('pass', 150, 40, Ac + Bc + Cc + Ac + Bc, target=-16.1, scale={11, 1, 2, 4, 6, 7, 9, 10})
A = ["F#5:.75 F#5:.75 E5:.5 D5:.5 E5:.5 F#5:1", "D5:.75 D5:.75 B4:.5 D5:1.5 r:.5", "E5:.75 E5:.75 D5:.5 C#5:.5 D5:.5 E5:1", "C#5:.75 C#5:.75 A4:.5 C#5:1.5 r:.5",
     "F#5:.75 F#5:.75 E5:.5 D5:.5 E5:.5 F#5:1", "G5:.75 G5:.75 F#5:.5 D5:1 B4:1", "C#5:.75 D5:.75 E5:.5 A5:1 G5:.5 E5:.5", "F#5:1.5 E5:.5 C#5:.5 A#4:.5 F#4:1"]
T = ["B4:1 D5:1 G5:1.5 F#5:.5", "E5:2 C#5:1 E5:1", "D5:1.5 E5:.5 F#5:2", "r:.5 B4:.5 D5:.5 F#5:.5 E5:1 D5:1", "B4:1 D5:1 G5:1.5 A5:.5", "E5:1.5 F#5:.5 E5:1 C#5:1", "C#5:1 E5:1 A#4:1 C#5:1", "F#5:3 r:1"]
C = ["E5:1.5 F#5:.5 G5:2", "A5:1 F#5:1 C#5:2", "D5:1.5 E5:.5 G5:1 D5:1", "E5:3 r:1", "G5:1.5 F#5:.5 E5:2", "F#5:1 E5:1 C#5:2", "B4:1 D5:1 C#5:1 E5:1", "F#5:1 A#4:1 C#5:1 E5:1"]
quiet = lambda b: 16 <= b < 24
lead = B.part('lead', 'surge:Leads/Sync Lead', -19, send=.25, width=.6); body = B.part('body', 'surge:Leads/Classic Lead 2', -23, send=.25)
arp = B.part('arp', 'surge:Plucks/Trancy', -25, send=.3, pan=-.25, width=.7); bass = B.part('bass', 'surge:Basses/Lord Sawtooth', -22, send=.02)
pad = B.part('pad', 'surge:Polysynths/Juno-60 Strings', -28, send=.2, width=.6); kit = B.part('kit', 'kit:club', -21.5, send=.05)
for P in (lead, body): B.tune(P, 0, A + T + C + A + T)
B.arp(arp, 66, step=.25, shape='updown', n=4, vel=80, only=lambda b: not quiet(b)); B.arp(arp, 66, step=.5, shape='up', n=4, vel=72, only=quiet)
for b in range(40):                                                          # the galloping octave bass
    r = B.bass_root(B.chord_at(b * 4), 35); r2 = B.bass_root(B.chord_at(b * 4 + 2), 35)
    for i in range(4):
        q = r if i < 2 else r2
        for d, m, v in ((0, q, 100), (.5, q + 12, 92), (.75, q + 12, 80)): bass.add(b * 4 + i + d, .22, m, v if not quiet(b) else v - 14)
B.pad(pad, 62, 3, 74, only=quiet); B.pad(pad, 66, 3, 64, only=lambda b: 8 <= b < 16 or b >= 32)
B.drums(kit, [b for b in range(40) if not quiet(b)], kick='x...x...x...x...', clap='....x.......x...', hat='o.oxo.oxo.oxo.ox', ohat='..x...x...x...x.')
B.drums(kit, range(16, 22), kick='x.......x.......', hat='o.o.o.o.o.o.o.o.', clap='............x...'); B.drums(kit, [22], kick='x...x...x...x...', snare='x...x...x...x...'); B.drums(kit, [23], kick='x...x...x...x...', snare='x.x.x.x.xxxxxxxx')
B.drums(kit, [0, 8, 24, 32], crash='x...............'); B.drums(kit, [7, 15, 31, 39], ltom='............x...', mtom='.............x..', htom='..............xx')
strg = B.part('strg', 'muse:vn1', -22, final=True, send=.15, width=.4); harm = B.part('harm', 'surge:Leads/Classic Lead 1', -25, final=True, send=.25, pan=.25); fk = B.part('fk', 'kit:club', -28, final=True)
for t, d, sym in B.chords: strg.add(t, d, voicing(sym, 74, 1)[0], 96)
B.harmonize(lead, harm, B.scale - {10}, -2, -6); B.drums(fk, range(40), shaker='xoxoxoxoxoxoxoxo'); B.drums(fk, range(0, 40, 4), crash='x...............')
if __name__ == '__main__': B.finish(lead=('lead', 'body'))
