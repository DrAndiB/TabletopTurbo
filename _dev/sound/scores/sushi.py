"""The sushi belt: bright city pop in E major, 4/4, 140 bpm, 36 bars (61.714286 s). Original material.
A (0-7) a sax tune that runs up and leans back, B (8-15) it soars over the falling chords, both again, then a four-bar tag.
Real sax (VCSL, CC0), Muse Sounds drums, Surge electric piano, slap bass and brass. Final lap: glockenspiel on the tune, brass."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc = ['Emaj7', 'C#m7', 'Amaj7', 'B', 'Emaj7', 'C#m7', 'F#m7 B', 'E'], 'Amaj7 G#m7 F#m7 B7 Amaj7 G#m7 C#m7 B7'.split()
B = Band('sushi', 140, 36, Ac + Bc + Ac + Bc + ['Amaj7', 'B7', 'G#m7', 'C#m7 B7'], target=-16.4, scale={4, 6, 8, 9, 11, 1, 3})
A = ["r:.5 B4:.5 E5:.5 F#5:.5 G#5:1 F#5:.5 E5:.5", "E5:1.5 C#5:.5 B4:1 r:1", "r:.5 C#5:.5 E5:.5 F#5:.5 G#5:.5 A5:.5 G#5:.5 E5:.5", "F#5:2 D#5:1 r:1", "r:.5 B4:.5 E5:.5 F#5:.5 G#5:1 F#5:.5 E5:.5", "G#5:1.5 E5:.5 C#5:1 r:1", "A4:.5 C#5:.5 E5:.5 F#5:.5 D#5:.5 F#5:.5 A5:.5 F#5:.5", "E5:1 G#5:.5 E5:1.5 r:1"]
T = ["C#5:1 E5:1 G#5:1.5 F#5:.5", "F#5:1 D#5:1 B4:2", "A4:1 C#5:1 E5:1.5 C#5:.5", "D#5:1.5 F#5:.5 A5:2", "G#5:1 E5:1 C#5:1 E5:1", "D#5:1.5 F#5:.5 B4:2", "E5:.5 G#5:.5 E5:.5 C#5:.5 B4:1 C#5:1", "D#5:1 F#5:1 A5:1 F#5:1"]
G = ["C#5:.5 E5:.5 A5:1 G#5:.5 E5:.5 C#5:1", "D#5:.5 F#5:.5 A5:1 F#5:1 D#5:1", "B4:.5 D#5:.5 G#5:1 F#5:.5 D#5:.5 B4:1", "E5:1 C#5:1 D#5:1 F#5:1"]
lead = B.part('lead', 'vcsl:Reed Aerophones/Saxello', -19, send=.25, width=.4); ep = B.part('ep', 'surge:Keys/EP 1', -23.5, send=.2, pan=-.25, width=.6); chop = B.part('chop', 'basic:egtr:clean', -25, send=.15, pan=.35, width=.5)
bass = B.part('bass', 'surge:Basses/FM Slap', -22, send=.02); kit = B.part('kit', 'muse:kit', -21, send=.06, width=.6); pad = B.part('pad', 'surge:Polysynths/Juno-60 Strings', -29, send=.2, width=.6)
B.tune(lead, 0, A + T + A + T + G)
B.comp_(ep, '..x...x...x..x..', 63, 4, 84); B.comp_(chop, 'x.o.x.o.x.o.x.oo', 69, 3, 80, length=.15); B.pad(pad, 64, 3, 70, only=lambda b: b // 8 in (1, 3) or b >= 32)
B.bassline(bass, 40, 'funk', 98)
B.drums(kit, range(36), kick='x.....x.x.....x.', snare='....x.......x...', hat='x.x.x.x.x.x.x.x.'); B.drums(kit, [b for b in range(36) if b // 8 in (1, 3)], ohat='..............x.'); B.drums(kit, [7, 15, 23, 31, 35], htom='............x...', mtom='.............x..', ltom='..............xx'); B.drums(kit, [0, 8, 16, 24, 32], crash='x...............')
glk = B.part('glk', 'muse:glk', -25, final=True, send=.2, width=.5); br = B.part('br', 'muse:tpt', -23, final=True, send=.15, pan=.2, width=.4); br2 = B.part('br2', 'muse:tbn', -25, final=True, send=.15, pan=-.2, width=.4); fk = B.part('fk', 'kit:club', -29, final=True)
B.tune(glk, 0, A + T + A + T + G, shift=12)
for b in range(36):
    v = voicing(B.chord_at(b * 4), 67, 3); w = voicing(B.chord_at(b * 4 + 2.5), 67, 3)
    for t, c in (((0, v), (2.5, w), (3, w)) if b % 2 else ((3, w),)): br.add(b * 4 + t, .45, c[2], 104); br2.add(b * 4 + t, .45, c[1] - 12, 100)
B.drums(fk, range(36), shaker='xoxoxoxoxoxoxoxo', clap='....x.......x...')
if __name__ == '__main__': B.finish(lead=('lead',))
