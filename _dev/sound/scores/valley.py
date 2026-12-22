"""The sandstorm: a fast saidi in B hijaz, 4/4, 150 bpm, 40 bars (64.0 s). Original material.
Violins in unison like an Egyptian orchestra, zither off-beats, lute, plucked basses, darbuka. A B A C A. Final lap: brass
stabs with the trumpets on the answers. Muse Sounds and VCSL (CC0)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from band import *

Ac, Bc, Cc = 'B C B B Am C Am B'.split(), 'Em Am Em B Em C Am B7'.split(), 'C B Am B C B Am B'.split()
B = Band('valley', 150, 40, Ac + Bc + Ac + Cc + Ac, target=-16.8, scale={11, 0, 3, 4, 6, 7, 9})
A = ["F#5:.5 G5:.25 F#5:.25 E5:.5 D#5:.5 C5:.5 D#5:.5 B4:1", "E5:.5 G5:.5 F#5:.5 E5:.5 C5:1 E5:1", "D#5:.5 E5:.25 D#5:.25 C5:.5 B4:.5 A4:.5 C5:.5 B4:1", "F#4:.5 B4:.5 D#5:.5 F#5:.5 E5:.5 D#5:.5 B4:1",
     "E5:.5 A5:.5 G5:.5 E5:.5 C5:.5 E5:.5 A4:1", "G4:.5 C5:.5 E5:.5 G5:.5 F#5:.5 E5:.5 C5:1", "A4:.5 C5:.5 E5:.5 C5:.5 A4:.5 B4:.5 C5:.5 A4:.5", "B4:.5 C5:.25 B4:.25 A4:.5 F#4:.5 B4:1 r:1"]
T = ["B4:1 E5:1.5 F#5:.5 G5:1", "A5:1.5 G5:.5 E5:2", "G5:1 F#5:.5 E5:.5 B4:2", "D#5:1 F#5:1 B4:2", "E5:1 G5:1.5 F#5:.5 E5:1", "C5:1 E5:1 G5:2", "A5:1 G5:.5 E5:.5 C5:1 A4:1", "B4:.5 D#5:.5 F#5:.5 A5:.5 F#5:1 D#5:1"]
C = ["G5:.5 E5:.5 G5:.5 E5:.5 C5:1 E5:1", "F#5:.5 D#5:.5 F#5:.5 D#5:.5 B4:1 D#5:1", "E5:.5 C5:.5 E5:.5 C5:.5 A4:1 C5:1", "B4:.5 C5:.5 D#5:.5 E5:.5 F#5:1 r:1",
     "G5:.5 A5:.5 G5:.5 E5:.5 C5:.5 E5:.5 G5:1", "F#5:.5 G5:.5 F#5:.5 D#5:.5 B4:.5 D#5:.5 F#5:1", "E5:.5 F#5:.5 E5:.5 C5:.5 A4:.5 C5:.5 E5:1", "D#5:.5 C5:.5 B4:.5 A4:.5 B4:.5 C5:.5 D#5:.5 E5:.5"]
lead = B.part('lead', 'muse:vn1', -16.7, send=.12, width=.35); lo = B.part('lo', 'muse:va', -23, send=.12, width=.35); qan = B.part('qanun', QANUN, -23, send=.2, pan=.3, width=.5); oud = B.part('oud', OUD, -24, send=.1, pan=-.3, width=.4)
bass = B.part('bass', 'muse:cb:pizz.', -21.5, send=.05, width=.4); kit = B.part('kit', 'kit:darb', -20, send=.12, width=.7)
B.tune(lead, 0, A + T + A + C + A); B.tune(lo, 8, T, shift=-12, vel=84); B.tune(lo, 24, C, shift=-12, vel=84); B.comp_(qan, 'x.x.x.x.x.x.x.x.', 71, 2, 80); B.comp_(oud, 'x..x..x.x..x..x.', 57, 3, 86)
for t, d, sym in B.chords: r = B.bass_root(sym, 35); r += 12 if r < 38 else 0; bass.add(t, .9, r, 98); bass.add(t + 1.5, .45, r, 88); bass.add(t + 2, .9, r, 94); bass.add(t + 3, .9, r + 7 if r < 44 else r - 5, 86)
B.drums(kit, range(40), kick='x.....x.x.......', snare='..x.........x...', rim='....oo..oo.o..oo', tamb='....x.......x...', ltom='x.......x.......'); B.drums(kit, [7, 15, 23, 31, 39], mtom='......x.x.xxxxxx'); B.drums(kit, [0, 8, 16, 24, 32], crash='x...............')
tp = B.part('tp', 'muse:tpt', -21.5, final=True, send=.12, pan=.2, width=.4); tb = B.part('tb', 'muse:tbn', -23, final=True, send=.12, pan=-.2, width=.4); fk = B.part('fk', 'kit:darb', -24, final=True, send=.1)
for b in range(40):
    v = voicing(B.chord_at(b * 4), 67, 3)
    for t in (0, 1.5): tp.add(b * 4 + t, .4, v[2], 104); tb.add(b * 4 + t, .4, v[0] - 12 if v[0] - 12 >= 40 else v[0], 100)
    if b % 4 == 3: tp.add(b * 4 + 3, .4, v[1], 96); tp.add(b * 4 + 3.5, .4, v[2], 100)
B.drums(fk, range(40), shaker='xxxxxxxxxxxxxxxx', clap='....x..x....x...', htom='..........x...x.')
if __name__ == '__main__': B.finish(lead=('lead',))
