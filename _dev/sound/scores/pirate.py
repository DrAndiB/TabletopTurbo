"""The pirates: a stamping shanty reel in D minor, 4/4, 138 bpm, 36 bars (62.608696 s). Original material.
Accordion (MuseScore's basic set) with a harmonica (VCSL, CC0) on the refrain, squeezed off-beats, plucked bass, frame drum
boots and tambourine. A B A B and a four-bar turn. Final lap: fiddles on the tune, hand claps, a horn drone."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from band import *

Ac, Bc = ['Dm', 'C', 'Dm', 'A', 'Dm', 'C', 'Bb A', 'Dm'], ['F', 'C', 'Dm', 'A', 'Bb', 'F', 'Gm A', 'Dm']
B = Band('pirate', 138, 36, Ac + Bc + Ac + Bc + ['Dm', 'C', 'Bb A', 'Dm'], target=-15.4, scale={2, 4, 5, 7, 9, 10, 0, 1}); B.flats = True
A = ["D5:.5 D5:.5 A4:.5 D5:.5 F5:1 E5:.5 D5:.5", "E5:.5 C5:.5 G4:.5 C5:.5 E5:1 D5:.5 C5:.5", "D5:.5 D5:.5 F5:.5 D5:.5 A5:1 G5:.5 F5:.5", "E5:1 C#5:.5 E5:.5 A4:1 r:1", "F5:.5 F5:.5 E5:.5 D5:.5 A4:1 D5:.5 F5:.5", "G5:.5 G5:.5 F5:.5 E5:.5 C5:1 E5:.5 G5:.5", "F5:.5 D5:.5 Bb4:.5 D5:.5 C#5:.5 E5:.5 A4:1", "D5:1 D5:.5 E5:.5 D5:1 r:1"]
T = ["A5:1.5 G5:.5 F5:1 C5:1", "G5:1.5 F5:.5 E5:1 C5:1", "F5:1.5 E5:.5 D5:1 A4:1", "C#5:1 E5:1 A5:1 r:1", "F5:1 D5:.5 F5:.5 Bb4:1 D5:1", "A4:.5 C5:.5 F5:1 A5:1 F5:1", "G5:.5 F5:.5 D5:.5 Bb4:.5 C#5:.5 E5:.5 G5:.5 E5:.5", "D5:1 A4:.5 D5:.5 D5:1 r:1"]
G = ["D5:.5 F5:.5 A5:.5 F5:.5 D5:1 A4:1", "C5:.5 E5:.5 G5:.5 E5:.5 C5:1 G4:1", "Bb4:.5 D5:.5 F5:.5 D5:.5 C#5:.5 E5:.5 A5:.5 E5:.5", "D5:1 D5:.5 E5:.5 D5:1 r:1"]
lead = B.part('lead', 'basic:acc', -18.5, send=.12, width=.5); mh = B.part('mh', 'vcsl:Harmonica-Hohner-Super64|_Vib_[A-G]', -22, send=.2, pan=.15, width=.4); sq = B.part('sq', 'basic:acc', -24, send=.1, pan=-.3, width=.4)
bass = B.part('bass', 'muse:cb:pizz.', -21.5, send=.05, width=.4); vc = B.part('vc', 'muse:vc:pizz.', -24, send=.05, width=.4); kit = B.part('kit', 'kit:darb', -20.5, send=.1, width=.7)
M = A + T + A + T + G
B.tune(lead, 0, M, legato=.95); B.tune(mh, 8, T); B.tune(mh, 24, T); B.comp_(sq, '..x...x...x...x.', 62, 3, 88, length=.3)
for t, d, sym in B.chords:
    r = B.bass_root(sym, 38); f = r + 7 if r < 43 else r - 5; bass.add(t, .8, r, 100); vc.add(t, .8, r + 12, 90)
    if d >= 4: bass.add(t + 1, .8, f, 84); bass.add(t + 2, .8, r, 96); bass.add(t + 3, .8, f, 84); vc.add(t + 2, .8, r + 12, 86)
    else: bass.add(t + 1, .8, r, 84)
B.drums(kit, range(36), ltom='x.......x.......', htom='....x.......x...', tamb='..x...x...x...x.', rim='x..xx..xx..xx.xx'); B.drums(kit, [7, 15, 23, 31, 35], mtom='....x...x.x.xxxx'); B.drums(kit, [0, 8, 16, 24, 32], crash='x...............')
fd = B.part('fd', 'muse:vn1', -20.5, final=True, send=.1, pan=-.15, width=.35); hn = B.part('hn', 'muse:hn', -24, final=True, send=.15, width=.4); fk = B.part('fk', 'kit:jungle', -24, final=True, send=.1)
B.tune(fd, 0, M)
for t, d, sym in B.chords: r = B.bass_root(sym, 45); hn.add(t, d * .95, r + (12 if r < 50 else 0), 92)
B.drums(fk, range(36), clap='....x.......x.x.', kick='x...x...x...x...', shaker='xoxoxoxoxoxoxoxo')
if __name__ == '__main__': B.finish(lead=('lead',))
