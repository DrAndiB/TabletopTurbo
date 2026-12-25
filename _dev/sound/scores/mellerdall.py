"""The frozen gorge: an alpine polka in G major, 4/4, 126 bpm, 32 bars (60.952381 s). Original material.
A (0-7) a clarinet trips up the chord, B (8-15) yodel leaps, A, C (24-31) from E minor back home.
Clarinet and trumpet over accordion, steel guitar and tuba, rope snare (VCSL, CC0). Final lap: a trumpet in thirds, piccolo, sleigh bells."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc, Cc = 'G D7 G C G D7 D7 G'.split(), 'C G D7 G C G A7 D7'.split(), 'Em Am D7 G C G D7 G'.split()
B = Band('mellerdall', 126, 32, Ac + Bc + Ac + Cc, target=-16.7, scale={7, 9, 11, 0, 2, 4, 6, 1})
A = ["D5:.5 G5:.25 A5:.25 B5:.5 G5:.5 D5:.5' G5:.5' B5:1", "C6:.5 A5:.25 B5:.25 C6:.5 A5:.5 F#5:.5' A5:.5' D5:1", "B5:.5 G5:.25 A5:.25 B5:.5 D6:.5 G5:1 B5:1", "C6:.5' E6:.5' C6:.5' G5:.5' E5:1 r:1", "D5:.5 G5:.25 A5:.25 B5:.5 G5:.5 D6:.5' B5:.5' G5:1", "A5:.5 F#5:.25 G5:.25 A5:.5 C6:.5 A5:1 F#5:1", "D5:.25 E5:.25 F#5:.25 G5:.25 A5:.5 B5:.5 C6:.5' A5:.5' F#5:1", "G5:.5' B5:.5' D6:.5' B5:.5' G5:1 r:1"]
T = ["G4:.5 E5:1 C5:.5 G5:1 E5:1", "D5:.5 B5:1 G5:.5 D5:2", "A4:.5 F#5:1 D5:.5 C6:1 A5:1", "B5:.5 G5:1 D5:.5 G5:2", "G5:.5 E6:1 C6:.5 G5:1 E5:1", "D5:.5 B5:1 G5:.5 D6:2", "C#6:.5 A5:.5 E5:.5 G5:.5 C#6:1 E6:1", "D6:.5' C6:.5' A5:.5' F#5:.5' D5:1 r:1"]
C = ["E5:.5 B5:.5 G5:.5 B5:.5 E6:1 B5:1", "C6:.5 A5:.5 E5:.5 A5:.5 C6:1 A5:1", "F#5:.5 A5:.5 D6:.5 C6:.5 A5:1 F#5:1", "G5:.5 B5:.5 D6:1 B5:2", "E6:.5' D6:.5' C6:.5' G5:.5' E5:.5' G5:.5' C6:1", "D6:.5' B5:.5' G5:.5' D5:.5' G5:.5' B5:.5' D6:1", "C6:.25 B5:.25 A5:.25 G5:.25 F#5:.5 A5:.5 D5:.5 F#5:.5 A5:1", "G5:1 D5:.5 D5:.5 G5:1 r:1"]
M = A + T + A + C
cl = B.part('cl', 'muse:cl#Clarinet in Bb', -18.5, send=.15, width=.4); tp = B.part('tp', 'muse:tpt#Trumpet', -20.5, send=.18, pan=.15, width=.4); acc = B.part('acc', 'basic:acc', -22.5, send=.1, pan=-.25, width=.5); gtr = B.part('gtr', 'muse:nylon#Acoustic Steel Picked', -23.5, send=.06, pan=.3, width=.5)
tba = B.part('tba', 'muse:tba', -20, send=.06, width=.4); kit = B.part('kit', 'kit:xmas', -23, send=.1, width=.6)
B.tune(cl, 0, M); B.tune(tp, 8, T, shift=-12, vel=92)
B.comp_(acc, '..x...x...x...x.', 64, 3, 88, length=.3); B.comp_(gtr, '..x...x...x...x.', 59, 4, 88, length=.35); B.bassline(tba, 35, 'oompah', 100)
B.drums(kit, range(32), kick='x.......x.......', snare='..x...x...x...x.', tamb='x...o...x...o...'); B.drums(kit, [7, 15, 23, 31], snare='x.x.x.x.xxx.x.x.'); B.drums(kit, [0, 8, 16, 24], crash='x...............'); B.drums(kit, [3, 11, 19, 27], rim='........x.x.x...')
tp2 = B.part('tp2', 'muse:tpt#Trumpet', -21.5, final=True, send=.18, pan=-.2, width=.4); picc = B.part('picc', 'muse:picc', -24, final=True, send=.2, pan=.2, width=.4); fk = B.part('fk', 'kit:xmas', -25.5, final=True, send=.1)
B.under(cl, tp2, 3, -4); B.tune(picc, 0, M); B.drums(fk, range(32), tamb='x.x.x.x.x.x.x.x.', snare='x...x...x...x...', clap='....x.......x...')
if __name__ == '__main__': B.finish(lead=('cl', 'tp'))
