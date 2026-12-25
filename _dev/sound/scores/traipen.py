"""The kitchen after midnight mass: an organ trio in F, slow swing, 4/4, 100 bpm, 24 bars (57.6 s). Original material.
A (0-7) the Hammond noses round the chord, B (8-15) the guitar takes over on B flat, A with a new last bar.
Hammond organ and Les Paul (Muse Keys, Muse Guitars), walking bass, ride and rim. Final lap: vibraphone, tenor sax, sleigh bells."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc = 'Fmaj7 Dm7 Gm7 C7 Am7 D7 Gm7 C7'.split(), 'Bbmaj7 Bdim7 Fmaj7 D7 Gm7 C7 Fmaj7 C7'.split()
B = Band('traipen', 100, 24, Ac + Bc + Ac, target=-15.5, scale={5, 7, 9, 10, 0, 2, 4, 6, 11, 8}); B.flats = True
A = swing(["C5:L D5:S F5:1 A5:L G5:S F5:1", "r:L D5:S F5:L A5:S C6:2", "Bb5:L A5:S G5:1 D5:L F5:S Bb4:1", "E5:M D5:L C5:2", "r:L E5:S G5:L A5:S C6:1 A5:1", "F#5:L A5:S C6:L A5:S F#5:1 D5:1", "G5:L Bb5:S A5:L G5:S F5:L D5:S Bb4:1", "C5:1 r:L G4:S Bb4:L D5:S E5:1"])
T = swing(["F5:2 D5:L F5:S A5:1", "G#5:2 F5:L D5:S B4:1", "C5:L F5:S A5:1 G5:L F5:S E5:1", "F#5:M A5:L C5:2", "D5:1 G5:1 Bb5:L A5:S G5:1", "E5:L G5:S Bb5:1 A5:L G5:S E5:1", "F5:M A5:L F5:L C5:S A4:1", "Bb4:L C5:S E5:1 G5:L E5:S C5:1"])
Z = swing(["C5:L E5:S G5:L Bb5:S A5:L G5:S E5:1"])
org = B.part('org', 'muse:organ#Hammond Organ', -18.5, send=.12, width=.6); gtr = B.part('gtr', 'muse:egtr#Electric LP - Clean', -18.5, send=.15, pan=.15, width=.4); comp = B.part('comp', 'muse:organ#Hammond Organ', -25, send=.12, pan=-.25, width=.6); chop = B.part('chop', 'muse:egtr#Electric LP - Clean', -25.5, send=.1, pan=.35, width=.4)
bass = B.part('bass', 'muse:cb:pizz.', -19.5, send=.04, width=.4); kit = B.part('kit', 'muse:kit', -23, send=.06, width=.6)
B.tune(org, 0, A); B.tune(gtr, 8, T, vel=96); B.tune(org, 16, A[:7] + Z)
B.comp_(comp, 'x....x......', 60, 3, 74, sub=3, only=lambda b: 8 <= b < 16); B.comp_(chop, '...x.....x..', 62, 4, 80, length=.25, sub=3, only=lambda b: not 8 <= b < 16)
B.bassline(bass, 40, 'walk', 98)
B.drums(kit, range(24), ride='x..x.xx..x.x', hat='...x.....x..', rim='.........x..', kick='x.....o.....'); B.drums(kit, [7, 15, 23], snare='......x.xx.x'); B.drums(kit, [0, 8, 16], crash='x...........')
vib = B.part('vib', 'muse:vib#Vibraphone', -22, final=True, send=.2, pan=-.2, width=.5); ts = B.part('ts', 'muse:cl#Tenor Saxophone', -22, final=True, send=.15, pan=.2, width=.4); fk = B.part('fk', 'kit:xmas', -25, final=True, send=.1)
B.tune(vib, 0, A + T + A[:7] + Z)
for t, d, sym in B.chords: v = voicing(sym, 58, 4); ts.add(t, 1.9, v[2], 88); ts.add(t + 2 + 2 / 3, 1.2, v[1], 82)
B.drums(fk, range(24), tamb='x..x..x..x..', shaker='..o..o..o..o')
if __name__ == '__main__': B.finish(lead=('org', 'gtr'))
