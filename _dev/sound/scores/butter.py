"""The butter dish: greasy funk in E dorian, 4/4, 112 bpm, 28 bars (60.0 s). Original material.
A (0-7) a tenor sax riff that slips off the beat, B (8-15) it sings over major sevenths, A, and a four-bar vamp.
Real tenor sax (VCSL, CC0), Muse Sounds drums and horns, Surge clavinet-like pluck and slap bass. Final lap: the horn section."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc = ['Em7', 'A7', 'Em7', 'A7', 'Em7', 'A7', 'G A7', 'Em7'], 'Cmaj7 Bm7 Am7 D7 Cmaj7 Bm7 Am7 B7'.split()
B = Band('butter', 112, 28, Ac + Bc + Ac + 'Em7 A7 Em7 B7'.split(), target=-15.9, scale={4, 6, 7, 9, 11, 1, 2, 0, 3})
R1, R2 = "E5:.25 r:.25 D5:.25 E5:.25 r:.5 B4:.5 r:.5 A4:.25 B4:.25 D5:.5 r:.5", "C#5:.5 A4:.25 C#5:.25 r:.5 E5:.5 r:.5 D5:.25 C#5:.25 A4:.5 r:.5"
A = [R1, R2, R1, "G4:.25 A4:.25 C#5:.5 E5:.5 G5:1 E5:.5 r:1", R1, R2, "B4:.5 D5:.5 G5:1 E5:.5 C#5:.5 A4:1", "E5:.25 r:.25 D5:.25 B4:.25 r:.5 E4:.5 r:2"]
T = ["B4:1.5 G4:.5 E5:2", "D5:1.5 B4:.5 F#5:2", "E5:1 C5:1 A4:1 C5:1", "D5:.5 F#5:.5 A5:1.5 F#5:.5 D5:1", "G5:1.5 E5:.5 B4:2", "F#5:1.5 D5:.5 A4:2", "C5:.5 D5:.5 E5:.5 G5:.5 E5:.5 D5:.5 C5:1", "B4:.5 D#5:.5 F#5:.5 A5:.5 r:.5 F#5:.5 B4:1"]
V = [R1, R2, "E5:.25 G5:.25 E5:.25 D5:.25 r:.5 E5:.5 r:.5 B4:.25 D5:.25 E5:.5 r:.5", "D#5:.5 r:.5 F#5:.5 r:.5 A5:.5 F#5:.5 D#5:.5 B4:.5"]
lead = B.part('lead', 'vcsl:Reed Aerophones/Tenor Saxophone', -19, send=.18, width=.4); clav = B.part('clav', 'surge:Plucks/CLRKSWRD', -24, send=.1, pan=-.3, width=.5); chop = B.part('chop', 'basic:egtr:clean', -26, send=.1, pan=.35, width=.5)
bass = B.part('bass', 'surge:Basses/FM Slap', -21, send=.02); kit = B.part('kit', 'muse:kit', -20.5, send=.05, width=.6); ep = B.part('ep', 'surge:Keys/Soft Suitcase', -26, send=.2, width=.6)
B.tune(lead, 0, A + T + A + V)
B.comp_(clav, '..x.xox.x.x.xox.', 60, 3, 90, length=.2); B.comp_(chop, 'oox.oox.oox.oox.', 68, 3, 78, length=.1); B.pad(ep, 62, 4, 74, only=lambda b: 8 <= b < 16)
B.bassline(bass, 40, 'funk', 102)
B.drums(kit, range(28), kick='x..x..x...x..x..', snare='....x..o.o..x..o', hat='x.xxx.xxx.xxx.xx'); B.drums(kit, [7, 15, 23, 27], htom='............x...', mtom='.............x..', ltom='..............xx'); B.drums(kit, [0, 8, 16, 24], crash='x...............')
h = [B.part('tp', 'muse:tpt', -23, final=True, send=.12, pan=.25, width=.4), B.part('tb', 'muse:tbn', -24, final=True, send=.12, pan=-.25, width=.4)]; fk = B.part('fk', 'kit:club', -29, final=True)
for b in range(28):
    for t in ((1.5, 3.5) if b % 2 == 0 else (0, 1.5, 2, 3.5)):
        v = voicing(B.chord_at(b * 4 + t), 66, 3); h[0].add(b * 4 + t, .3, v[2], 106); h[1].add(b * 4 + t, .3, v[1] - 12, 104)
B.drums(fk, range(28), cow='x...x...x...x...', shaker='xoxoxoxoxoxoxoxo')
if __name__ == '__main__': B.finish(lead=('lead',))
