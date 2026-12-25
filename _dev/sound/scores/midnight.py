"""Ten seconds to midnight: a brass party in B flat, funk, 4/4, 132 bpm, 32 bars (58.181818 s). Original material.
A (0-7) the section stabs its way up, B (8-15) it sings, A, C (24-31) the countdown: eight falling hits, a breath, and off it goes.
Trumpets and tenor sax (Muse Sounds), upright piano, slap bass, live kit. Final lap: trombones, glockenspiel, sleigh bells, claps."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc, Cc = ['Bb', 'Gm', 'Eb', 'F7', 'Bb', 'Gm', 'Cm F7', 'Bb'], 'Eb Bb Cm F7 Gm Eb C7 F7'.split(), ['Gm', 'D7', 'Gm', 'Eb', 'Bb', 'F7', 'Eb F7', 'Bb']
B = Band('midnight', 132, 32, Ac + Bc + Ac + Cc, target=-17, scale={10, 0, 2, 3, 5, 7, 9, 4, 6, 8}); B.flats = True
A = ["Bb4:.5' D5:.5' F5:.5' r:.5 Bb5:1 G5:.5 F5:.5", "G5:.5' F5:.5' D5:.5' r:.5 Bb4:1 r:1", "Eb5:.5' G5:.5' Bb5:.5' r:.5 G5:1 F5:.5 Eb5:.5", "F5:.5' r:.5 F5:.5' r:.5 A5:.5' A5:.5' F5:1", "Bb4:.5' D5:.5' F5:.5' r:.5 Bb5:1 C6:.5 Bb5:.5", "G5:.5' Bb5:.5' D5:.5' r:.5 G5:1 r:1", "Eb5:.5' C5:.5' Eb5:.5' G5:.5' F5:.5' A5:.5' C5:.5' Eb5:.5'", "D5:.5' Bb4:.5' r:.5 F5:.5' Bb4:1 r:1"]
T = ["Bb5:1 G5:1 Eb5:1.5 F5:.5", "F5:1 D5:1 Bb4:2", "C5:.5 Eb5:.5 G5:1 C6:1 Bb5:.5 G5:.5", "A5:1.5 F5:.5 C5:1 r:1", "D5:.5 G5:.5 Bb5:1 D6:1 Bb5:1", "G5:1 Bb5:.5 G5:.5 Eb5:2", "E5:.5' G5:.5' Bb5:.5' G5:.5' C6:1 Bb5:1", "A5:.5' A5:.5' r:.5 C6:.5' A5:.5' F5:.5' Eb5:.5' C5:.5'"]
C = ["D6:1'! C6:1'! Bb5:1'! A5:1'!", "A5:1'! F#5:1'! D5:1'! C5:1'!", "Bb4:1' D5:1' r:.5 G5:.5 Bb5:1", "G5:.5' Bb5:.5' Eb6:1 D6:.5 Bb5:.5 G5:1", "F5:.5 Bb5:.5 D6:1 C6:.5 Bb5:.5 F5:1", "Eb5:.5 A5:.5 C6:1 A5:.5 F5:.5 C5:1", "G5:.5' Eb5:.5' Bb5:.5' G5:.5' A5:.5' F5:.5' C6:.5' A5:.5'", "Bb5:1 F5:.5 D5:.5 Bb4:1 r:1"]
M = A + T + A + C; count = lambda b: b in (24, 25)
tp = B.part('tp', 'muse:tpt', -19, send=.15, width=.4); ts = B.part('ts', 'muse:cl#Tenor Saxophone', -21, send=.12, pan=-.2, width=.4); pno = B.part('pno', 'muse:pno#Upright Piano', -23.5, send=.1, pan=.3, width=.6); clav = B.part('clav', 'surge:Plucks/CLRKSWRD', -25.5, send=.1, pan=-.35, width=.5)
bass = B.part('bass', 'surge:Basses/FM Slap', -20.5, send=.02); kit = B.part('kit', 'muse:kit', -20, send=.06, width=.6); bell = B.part('bell', 'kit:xmas', -27, send=.1, pan=.3, width=.5)
B.tune(tp, 0, M); B.tune(ts, 0, M, shift=-12)
B.comp_(pno, '..x..x..x..x..x.', 64, 4, 86, length=.25, only=lambda b: not count(b)); B.comp_(clav, 'x.xo..x.x.xo..x.', 60, 3, 84, length=.2, only=lambda b: not count(b)); B.bassline(bass, 38, 'funk', 100, only=lambda b: not count(b))
for b in (24, 25):
    r = B.bass_root(B.chord_at(b * 4), 38)
    for t in range(4): bass.add(b * 4 + t, .3, r, 106); [pno.add(b * 4 + t, .3, m, 100) for m in voicing(B.chord_at(b * 4), 62, 4)]
go = [b for b in range(32) if not count(b)]
B.drums(kit, go, kick='x..x..x...x..x..', snare='....x..o.o..x..o', hat='x.xxx.xxx.xxx.xx'); B.drums(kit, [24, 25], kick='x...x...x...x...', snare='x...x...x...x...'); B.drums(kit, [26], htom='........x.......', mtom='.........xx.....', ltom='...........x....', snare='............xxxx'); B.drums(kit, [7, 15, 23, 31], htom='............x...', mtom='.............x..', ltom='..............xx'); B.drums(kit, [0, 8, 16, 27], crash='x...............'); B.drums(bell, go, tamb='....x.......x...', shaker='x.....o.x.....o.')
tb = B.part('tb', 'muse:tbn', -21, final=True, send=.15, pan=.2, width=.4); glk = B.part('glk', 'muse:glk', -25, final=True, send=.2, pan=-.2, width=.5); fk = B.part('fk', 'kit:xmas', -24.5, final=True, send=.1)
for b in range(32):
    for t in ((0, 1, 2, 3) if count(b) else (1.5, 2, 3.5) if b % 2 == 0 else (0, 1.5, 3)): tb.add(b * 4 + t, .3, voicing(B.chord_at(b * 4 + t), 57, 3)[2], 104)
B.tune(glk, 0, M, shift=12); B.drums(fk, range(32), tamb='x...x...x...x...', shaker='..o...o...o...o.', clap='....x.......x...')
if __name__ == '__main__': B.finish(lead=('tp', 'ts'))
