"""The letter office in the evening: a swing tune in B flat, 4/4, 112 bpm, 28 bars (60.0 s). Original material.
A (0-7) the vibraphone taps out letters and stops short, B (8-15) a longer thought over E flat, A, and a four-bar tag.
Suitcase piano, walking bass, ride cymbal and brushes-soft kit, wood blocks for the typewriter. Final lap: clarinet and tenor sax, sleigh bells."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc = 'Bbmaj7 Gm7 Cm7 F7 Dm7 G7 Cm7 F7'.split(), 'Ebmaj7 Edim7 Bbmaj7 G7 Cm7 F7 Bbmaj7 F7'.split()
B = Band('himmelsland', 112, 28, Ac + Bc + Ac + ['Cm7', 'F7', 'Bbmaj7 Gm7', 'Cm7 F7'], target=-15.5, scale={10, 0, 2, 3, 5, 7, 9, 11, 4, 1, 6}); B.flats = True
A = swing(["F5:L F5:S F5:L G5:S F5:L D5:M", "r:L G5:S F5:L D5:S Bb4:2", "Eb5:L Eb5:S Eb5:L F5:S Eb5:L C5:M", "r:L D5:S C5:L A4:S F4:2", "F5:L F5:S F5:L G5:S A5:L C6:M", "B5:L G5:S F5:L D5:S B4:2", "C5:L Eb5:S G5:L Bb5:S A5:L G5:S Eb5:1", "F5:1 r:L A4:S C5:L Eb5:S r:1"])
T = swing(["G5:2 Bb5:L G5:S D5:1", "G5:2 Bb5:L G5:S E5:1", "F5:L D5:S A5:1 F5:2", "F5:L D5:S B4:1 G4:1 B4:1", "C5:1 Eb5:1 G5:L F5:S Eb5:1", "A5:L G5:S Eb5:1 C5:1 A4:1", "Bb4:L D5:S F5:1 A5:L F5:S D5:1", "C5:1 r:L C5:S Eb5:L F5:S A5:1"])
Z = swing(["G5:L G5:S G5:L Bb5:S G5:L Eb5:M", "A5:L A5:S A5:L C6:S A5:L Eb5:M", "D6:1 Bb5:L A5:S G5:L F5:S D5:1", "Eb5:L D5:S C5:1 A4:L C5:S F5:1"])
M = A + T + A + Z
lead = B.part('lead', 'muse:vib#Vibraphone', -18.5, send=.2, width=.5); sax = B.part('sax', 'muse:cl#Alto Saxophone', -21, send=.2, pan=.15, width=.4); keys = B.part('keys', 'muse:pno#Suitcase Piano', -23, send=.15, pan=-.3, width=.6)
bass = B.part('bass', 'muse:cb:pizz.', -20, send=.04, width=.4); kit = B.part('kit', 'muse:kit', -23, send=.06, width=.6); tick = B.part('tick', 'kit:xmas', -27, send=.1, pan=.3, width=.5)
B.tune(lead, 0, M); B.tune(sax, 8, T, vel=84); lead.ride = [(8, 16, -3)]
B.comp_(keys, '...x..x.....' , 62, 4, 82, length=.5, sub=3, only=lambda b: b % 2 == 0); B.comp_(keys, 'x....x...x..', 62, 4, 78, length=.5, sub=3, only=lambda b: b % 2 == 1)
B.bassline(bass, 40, 'walk', 98)
B.drums(kit, range(28), ride='x..x.xx..x.x', hat='...x.....x..', kick='x.....o.....', snare='...o.....o.o'); B.drums(kit, [7, 15, 23, 27], snare='......x.xxxx'); B.drums(kit, [0, 8, 16, 24], crash='x...........')
B.drums(tick, [b for b in range(28) if b % 4 in (1, 3)], rim='......xooxoo'); B.drums(tick, [b for b in range(28) if b % 4 == 3], ohat='.........x..')
cl = B.part('cl', 'muse:cl', -22, final=True, send=.2, pan=-.2, width=.4); ts = B.part('ts', 'muse:cl#Tenor Saxophone', -23, final=True, send=.15, pan=.25, width=.4); fk = B.part('fk', 'kit:xmas', -25, final=True, send=.1)
B.tune(cl, 0, M); B.under(lead, ts, 7, -4); B.drums(fk, range(28), tamb='x..x..x..x..', shaker='..o..o..o..o')
if __name__ == '__main__': B.finish(lead=('lead', 'sax'))
