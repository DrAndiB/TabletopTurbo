"""Fridge Door: a cool, creeping funk in E dorian, 4/4, 112 bpm, 32 bars (68.571429 s). Original material.
A (0-7) a vibraphone asks in short phrases, B (8-15) steps up from C and hangs on B7; the second time a trumpet answers.
Vibraphone, clean guitar, Hammond, electric bass, drums (Muse Sounds), clavinet (Surge XT), celesta like ice. Final lap: horn section, tambourine."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from band import *
import amp

Ac, Bc = 'Em Em A Em Em G A Em'.split(), 'C D Em Em C D B7 B7'.split()
B = Band('fridge', 112, 32, (Ac + Bc) * 2, target=-15.5, scale={4, 6, 7, 9, 11, 1, 2, 0, 3})
A = ["r:.5 E5:.5 G5:.5 A5:.5 r:.5 B5:.5 A5:1", "r:.5 G5:.25 A5:.25 G5:.5 E5:.5 D5:.5 E5:1.5", "r:.5 C#5:.5 E5:.5 A5:.5 r:.5 G5:.5 E5:1", "r:.5 D5:.25 E5:.25 D5:.5 B4:.5 E5:2", "r:.5 E5:.5 G5:.5 A5:.5 r:.5 B5:.5 D6:1", "B5:.5 A5:.5 G5:.5 D5:.5 r:.5 B4:.5 D5:1", "C#5:.5 E5:.5 A5:1 G5:.5 F#5:.5 E5:1", "E5:.5 B4:.5 D5:.5 E5:.5 r:2"]
T = ["E5:1.5 G5:.5 C5:1 E5:1", "F#5:1.5 A5:.5 D5:1 F#5:1", "G5:.5 B5:.5 E5:1 r:.5 G5:.5 F#5:.5 E5:.5", "B4:.5 D5:.5 E5:2 r:1", "G5:1.5 E5:.5 C5:1 G5:1", "A5:1.5 F#5:.5 D5:1 A5:1", "B5:.5 A5:.5 F#5:.5 D#5:.5 B4:1 D#5:1", "F#5:.5 A5:.5 B5:1 r:2"]
Z = T[:6] + ["D#5:.5 F#5:.5 A5:.5 B5:.5 D#6:1 B5:1", "A5:.5 F#5:.5 D#5:.5 B4:.5 r:2"]
R = ["r:4", "r:2 r:.5 B4:.25 D5:.25 E5:1", "r:4", "r:2 G5:.5' E5:.5' D5:.5 B4:.5", "r:4", "r:2 r:.5 D5:.25 E5:.25 G5:1", "r:4", "r:1 E5:.5' G5:.5' A5:.5' B5:.5' r:1"]      # the trumpet's answers
vib = B.part('vib', 'muse:vib#Vibraphone', -18.5, send=.22, width=.5); clav = B.part('clav', 'surge:patches_3rdparty/LinnStrument MPE/Keys/Clavi', -23.5, send=.06, pan=.3, width=.5); gtr = B.part('gtr', 'muse:egtr#Electric SC - Clean', -24.5, send=.1, pan=-.35, width=.4)
org = B.part('org', 'muse:organ#Hammond Organ', -27, send=.12, pan=-.1, width=.6); bass = B.part('bass', 'muse:ebass#Electric Bass', -18.8, send=.02, width=.4); kit = B.part('kit', 'muse:kit', -20, send=.05, width=.6); ice = B.part('ice', 'muse:cel#Celesta', -26.5, send=.3, pan=.2, width=.5); tp = B.part('tp', 'muse:tpt#Trumpet', -21, send=.2, pan=.15, width=.4)
B.tune(vib, 0, A + T + A + Z, vel=94); B.tune(tp, 16, R, vel=88); B.tune(tp, 24, Z[:3], shift=-5 + 5, vel=82); tp.ride = [(24, 28, -4)]
B.comp_(clav, 'x..x..x...x..xo.', 62, 3, 92, length=.18); B.comp_(gtr, '....x.......x.o.', 67, 3, 90, length=.14); B.pad(org, 62, 3, 74); B.arp(ice, 84, step=.5, shape='down', n=4, vel=74, only=lambda b: b // 8 in (1, 3))
for k, (t, d, sym) in enumerate(B.chords):                              # the bass: root, pushed octave, a walk up into the next bar
    r = B.bass_root(sym, 33); m = r + (10 if chord(sym)[1][1] == 3 or '7' in sym else 9); nx = B.bass_root(B.chords[(k + 1) % len(B.chords)][2], 33)
    for a, l, p, v in ((0, .45, r, 104), (.75, .2, r, 78), (1.5, .3, r + 12, 96), (2, .2, r, 70), (2.5, .45, m, 92), (3, .4, r + 7, 90), (3.5, .4, nx - 1 if (nx - 1) % 12 in B.scale else nx - 2, 88)): bass.add(t + a, l, p, v)
B.drums(kit, range(32), kick='x..o......x..o..', snare='....x..o.o..x...', hat='x.x.xxx.x.x.x.xo'); B.drums(kit, [3, 11, 19, 27], ohat='..............x.'); B.drums(kit, [7, 15, 23, 31], htom='..........xx....', mtom='............xx..', ltom='..............xx'); B.drums(kit, [0, 16], crash='x...............')
br = B.part('br', 'muse:tpt', -21.5, final=True, send=.18, pan=.2, width=.5); tb = B.part('tb', 'muse:tbn', -22.5, final=True, send=.18, pan=-.2, width=.5); fk = B.part('fk', 'kit:darb', -27, final=True, send=.1)
for b in range(32):
    v = voicing(B.chord_at(b * 4), 68, 2)
    for a, l in ((0, .4), (1.5, .3)) if b % 2 == 0 else ((2.5, .3), (3, .7)): br.add(b * 4 + a, l, v[1], 100, ('accent',)); tb.add(b * 4 + a, l, v[0] - 12, 100, ('accent',))
B.drums(fk, range(32), tamb='..x...x...x...x.', clap='....x.......x...')
if __name__ == '__main__': B.finish(lead=('vib', 'tp'))
