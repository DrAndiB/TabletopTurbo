"""Duck Triathlon: three disciplines in F major, 4/4, 128 bpm, 32 bars (60.0 s). Original material.
A (0-7) an oboe waddles over tuba and plucked strings, B (8-15) swims in D minor with harp waves, A, C (24-31) flies: violins and flute in long arcs.
All Muse Sounds, wood block and triangle from VCSL. Final lap: glockenspiel, trumpets, piccolo, tambourine."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *

Ac, Bc, Cc = 'F C F F Bb F C C'.split(), 'Dm A Dm A Bb F G C'.split(), ['F', 'C', 'Dm', 'Bb', 'F', 'C', 'Bb C', 'F']
B = Band('duck', 128, 32, Ac + Bc + Ac + Cc, target=-15.5, scale={5, 7, 9, 10, 0, 2, 4, 1, 11, 6}); B.flats = True
A = ["A5:.5' C6:.5' A5:.5' F5:.5' C5:1 F5:1", "G5:.5' Bb5:.5' G5:.5' E5:.5' C5:1 E5:1", "F5:.5 G5:.5 A5:.5 Bb5:.5 C6:1 A5:1", "C6:.5' A5:.5' F5:.5' A5:.5' C5:2", "D5:1 F5:.5 Bb5:.5 D6:1.5 C6:.5", "C6:.5 A5:.5 F5:1 A5:1 C5:1", "E5:.5' G5:.5' Bb5:.5' G5:.5' E5:.5' G5:.5' C5:1", "D5:.5 E5:.5 F5:.5 F#5:.5 G5:1 r:1"]
T = ["D5:1.5 E5:.5 F5:1 A5:1", "G5:1 E5:.5 C#5:.5 A4:2", "D5:1.5 E5:.5 F5:1 A5:1", "C#6:1 A5:.5 G5:.5 E5:2", "D6:1.5 C6:.5 Bb5:1 F5:1", "C6:1.5 Bb5:.5 A5:1 F5:1", "B5:1 D6:.5 B5:.5 G5:1 B5:1", "C6:1 G5:.5 E5:.5 C5:1 r:1"]
C = ["F5:1 A5:1 C6:2", "E6:1.5 D6:.5 C6:1 G5:1", "A5:1 D6:1 F6:2", "F6:1 D6:1 Bb5:1 D6:1", "C6:1.5 A5:.5 F5:1 A5:1", "G5:1 C6:1 E6:1 C6:1", "D6:.5 Bb5:.5 F5:1 E5:.5 G5:.5 Bb5:1", "A5:.5' C6:.5' A5:.5' C6:.5' F5:1 r:1"]
ob = B.part('ob', 'muse:ob#Oboe', -18, send=.18, width=.4); bn = B.part('bn', 'muse:bn', -24, send=.12, pan=-.2, width=.4); pz = B.part('pz', 'muse:va:pizz.', -22.5, send=.12, pan=.3, width=.5); tb = B.part('tb', 'muse:tba', -20.5, send=.08, width=.4)
harp = B.part('harp', 'muse:hp#Harp', -21, send=.2, pan=-.25, width=.5); vn = B.part('vn', 'muse:vn1', -19, send=.25, pan=-.1, width=.5); fl = B.part('fl', 'muse:fl#Flute 1', -22, send=.2, pan=.15, width=.4); vc = B.part('vc', 'muse:vc', -25, send=.18, pan=.1, width=.5); kit = B.part('kit', 'kit:xmas', -24.5, send=.1, width=.7); sn = B.part('sn', 'muse:sd', -29, send=.1, width=.5)
B.tune(ob, 0, A + T + A, vel=98); B.tune(ob, 24, C, shift=-12, vel=92); B.tune(fl, 8, T, vel=84); B.tune(fl, 24, C, vel=92); B.tune(vn, 24, C, vel=100, legato=.99)
SHORT = lambda b: b // 8 in (0, 2)
B.comp_(pz, '..x...x...x...x.', 65, 3, 92, length=.2, only=SHORT); B.comp_(pz, '....x.......x...', 65, 3, 80, length=.2, only=lambda b: not SHORT(b))
B.arp(harp, 72, step=.25, shape='updown', n=4, vel=82, span=2, only=lambda b: b // 8 == 1); B.arp(harp, 70, step=.5, shape='updown', n=4, vel=86, span=2, only=lambda b: b // 8 == 3)
for t, d, sym in B.chords:
    b = int(t // 4); r = B.bass_root(sym, 34); f = r + 7 if r < 40 else r - 5
    if SHORT(b): [tb.add(t + i, .5, r if i % 4 == 0 else f, 96, ('staccato',)) for i in range(0, int(d), 2)]; [bn.add(t + i + .5, .25, voicing(sym, 53, 3)[1], 80, ('staccato',)) for i in range(0, int(d), 1)]
    else: tb.add(t, d * .9, r, 86); vc.add(t, d * .98, voicing(sym, 57, 3)[1], 84); bn.add(t, d * .95, voicing(sym, 53, 3)[0], 72)
B.drums(kit, [b for b in range(32) if SHORT(b)], kick='x.......o.......', rim='....x.x.....x.xo', hat='..x...x...x...x.'); B.drums(kit, range(8, 16), kick='x...............', ohat='x.......o.......', hat='..x.x.x...x.x.x.'); B.drums(kit, range(24, 32), kick='x...o...x...o...', ohat='x.......x.......', tamb='..o...o...o...o.')
B.drums(kit, [0, 8, 16, 24], crash='x...............')
for b in range(32):
    for a in ((1, 3) if b % 8 < 7 else (1, 2, 2.5, 3, 3.25, 3.5, 3.75)): sn.add(b * 4 + a, .2, 60, 84)
glk = B.part('glk', 'muse:glk', -23.5, final=True, send=.2, pan=-.25, width=.5); pic = B.part('pic', 'muse:picc', -23, final=True, send=.18, pan=.2, width=.4); tp = B.part('tp', 'muse:tpt', -22.5, final=True, send=.18, width=.4); fk = B.part('fk', 'kit:darb', -26, final=True, send=.1)
B.tune(glk, 0, A + T + A + C, shift=12, vel=84); B.tune(pic, 0, A + T + A, shift=12, vel=84); B.comp_(tp, 'x.....x.....x...', 65, 1, 92, length=.3, only=SHORT)
for t, d, sym in B.chords:
    if not SHORT(int(t // 4)): tp.add(t, d * .9, voicing(sym, 65, 1)[0], 90)
B.drums(fk, range(32), tamb='x.o.x.o.x.o.x.oo')
if __name__ == '__main__': B.finish(lead=('ob', 'vn', 'fl'))
