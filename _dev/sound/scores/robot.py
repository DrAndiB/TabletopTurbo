"""Robo Rumble: machine pop in E minor, 4/4, 140 bpm, 36 bars (61.714286 s). Original material; Surge XT's own patches.

 1-8 A    the hook: a stuttering, buzzing lead that jumps a fourth and back, answered a step lower
 9-16 B   long notes over the same machine, the robots try to sing
 17-24 A' the hook with the plucked arpeggio an octave up
 25-32 C  beeps and answers: lead and pluck take turns over a pedal, toms push into
 33-36    the stop-and-go turnaround on B7
 final lap: a second arpeggio, a harmony under the tune, open hats and cowbell
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from band import *

A, Bc, C = 'Em C G D Em C Am B'.split(), 'C D Em Em C D G B'.split(), 'Am Em C D Am Em B B7'.split()
B = Band('robot', 140, 36, A + Bc + A + C + ['Em', 'C', 'Am', 'B7'], target=-16.5, scale={4, 6, 7, 9, 11, 0, 2, 3})
HOOK = ["E5:.75 E5:.25' B4:.5' E5:.5' G5:1 F#5:.5' E5:.5'", "E5:.75 D5:.25' C5:.5' D5:.5' E5:1.5 r:.5", "D5:.75 D5:.25' B4:.5' D5:.5' G5:1 F#5:.5' D5:.5'", "A4:.5' B4:.5' A4:.5' D5:.5' F#5:1.5 r:.5",
        "E5:.75 E5:.25' B4:.5' E5:.5' G5:1 F#5:.5' E5:.5'", "G5:.75 F#5:.25' E5:.5' D5:.5' E5:1 C5:1", "C5:.75 C5:.25' A4:.5' C5:.5' E5:1 D5:.5' C5:.5'", "B4:.5' D#5:.5' F#5:.5' D#5:.5' B4:1.5 r:.5"]
SING = ["G5:1.5 E5:.5 C5:1 E5:1", "F#5:1.5 D5:.5 A4:1 D5:1", "E5:2.5 r:.5 B4:.5' E5:.5'", "G5:.5' F#5:.5' E5:.5' D5:.5' B4:1.5 r:.5",
        "E5:1.5 C5:.5 G4:1 C5:1", "F#5:1.5 E5:.5 D5:1 A4:1", "B4:.5' D5:.5' G5:1 F#5:.5' D5:.5' B4:1", "D#5:.5' r:.5 D#5:.5' r:.5 F#5:1.5 r:.5"]
BEEP = ["A4:.25' C5:.25' E5:.5' r:3", "G4:.25' B4:.25' E5:.5' r:3", "E5:.25' D5:.25' C5:.5' r:3", "D5:.25' E5:.25' F#5:.5' r:1 A4:.5' D5:.5' F#5:1",
        "A4:.25' C5:.25' E5:.5' r:3", "G4:.25' B4:.25' G5:.5' r:3", "F#5:.5' D#5:.5' B4:.5' D#5:.5' F#5:1 r:1", "A5:.5' F#5:.5' D#5:.5' B4:.5' D#5:1 F#5:1"]
REPLY = ["r:2 E5:.25' C5:.25' A4:.5' C5:.5' A4:.5'", "r:2 E5:.25' B4:.25' G4:.5' B4:.5' G4:.5'", "r:2 G4:.25' C5:.25' E5:.5' C5:.5' G4:.5'", "",
         "r:2 E5:.25' C5:.25' A4:.5' C5:.5' E5:.5'", "r:2 G5:.25' E5:.25' B4:.5' E5:.5' B4:.5'", "", ""]
TURN = ["E5:.5' r:1 E5:.5' r:1 B4:.5' E5:.5'", "E5:.5' r:1 C5:.5' r:1 G4:.5' C5:.5'", "C5:.5' r:1 A4:.5' r:1 C5:.5' E5:.5'", "D#5:.5' F#5:.5' A5:.5' F#5:.5' D#5:.5' B4:.5' r:1"]

lead = B.part('lead', 'surge:Leads/Rundfunk Funk', -19.5, send=.2, width=.5)   # lead 3 and bass 1 of the samples (work/candidates.py), chosen by ear
edge = B.part('edge', 'surge:Leads/Rundfunk Funk', -25, send=.2)          # the same sound once more, wide, behind it
pluck = B.part('pluck', 'surge:Plucks/Pure Square', -25, send=.25, pan=.25)
pluck.ride = [(24, 36, 5)]; lead.ride = [(24, 36, 2)]; edge.ride = [(24, 36, 2)]
arp = B.part('arp', 'surge:Plucks/Nice Pluck 2', -26, send=.3, pan=-.3, width=.6)
bass = B.part('bass', 'surge:Basses/Static 2', -22, send=.02)
kit = B.part('kit', 'kit:club', -22, send=.05)
for P in (lead, edge): B.tune(P, 0, HOOK + SING + HOOK + BEEP + TURN, legato=.88)
B.tune(pluck, 24, REPLY); B.tune(pluck, 32, TURN[:3], shift=-12)
B.arp(arp, 64, step=.25, shape='updown', n=3, vel=78, span=1, only=lambda b: b < 16)
B.arp(arp, 71, step=.25, shape='updown', n=3, vel=80, span=1, only=lambda b: 16 <= b < 32)
B.bassline(bass, 36, 'root8', 98, only=lambda b: b < 24)
for b in range(24, 32):
    r = B.bass_root(B.chord_at(b * 4), 36)
    for i in range(8): bass.add(b * 4 + i / 2, .3, r + (12 if i % 2 else 0), 96)
for b in range(32, 36):
    r = B.bass_root(B.chord_at(b * 4), 36)
    for t in (0, 1.5, 3, 3.5): bass.add(b * 4 + t, .4, r, 104)
B.drums(kit, range(0, 32), kick='x...x...x...x...', hat='o.x.o.x.o.x.o.x.', clap='....x.......x...')
B.drums(kit, range(16, 32), ohat='..x...x...x...x.')
B.drums(kit, [7, 15, 23], ltom='............x...', mtom='.............x..', htom='..............xx'); B.drums(kit, [30, 31], snare='x...x...x.x.xxxx')
B.drums(kit, range(32, 35), kick='x.....x.....x.x.', clap='....x.......x...', hat='o.x.o.x.o.x.o.x.'); B.drums(kit, [35], kick='x.....x.........', snare='....x...x.x.xxxx')
B.drums(kit, [0, 16], crash='x...............')

arp2 = B.part('arp2', 'surge:Plucks/Square Pop', -25, final=True, send=.3, pan=.35)
harm = B.part('harm', 'surge:Leads/Classic Lead 1', -25, final=True, send=.25, pan=-.2)
fkit = B.part('fkit', 'kit:club', -28, final=True, send=.05)
B.arp(arp2, 76, step=.5, shape='down', n=3, vel=84, only=lambda b: b < 32)
B.harmonize(lead, harm, B.scale - {3}, steps=-2, vel=-6)
B.drums(fkit, range(0, 32), ohat='..x...x...x...x.', cow='x..x..x.....x...', shaker='xoxoxoxoxoxoxoxo'); B.drums(fkit, [0, 8, 16, 24], crash='x...............')

if __name__ == '__main__': B.finish(lead=('lead', 'edge', 'pluck'))
