"""Opening Night: a theatrical overture-waltz in G minor, 3/4, 156 bpm, 48 bars (55.384615 s). Original material.
Written as a score (tools/rx.py), played by MuseScore 4 with Muse Sounds, mixed here.

 bars  1-8   A   the hook on the oboe: a sighing half step, up a fourth, the same again, then a tumble; the answer lower
 bars  9-16  A'  again with the violins, clarinet quavers chattering underneath
 bars 17-32  B   B flat major, chest out: violins and cellos in octaves; the hook's sigh creeps back in at bar 29
 bars 33-40  C   stage fright: clarinet and bassoon on tiptoe over a creeping bass, one step higher every bar
 bars 41-48  A'' the hook, everybody, turning on to the dominant so that bar 1 answers bar 48
 final lap       brass, timpani, snare drum and cymbals: fanfares in the tune's gaps, trombones on the B tune

python scores/stage.py             check the score only
python scores/stage.py --render    play the stems with MuseScore (some minutes), then check every note
python scores/stage.py --mix [--encode ../..]    mix, measure, and write audio/music/stage.mp3 and stage-final.mp3
"""
import os, re, subprocess, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'tools'))
import rx
from rx import Part, Score, KIND, PERC

NAME, BPM, BARS, LEAD = 'stage', 156, 48, 2          # LEAD: empty bars in front, cut off in the mix
LOOP = BARS * 3 * 60 / BPM
OUT = os.path.join(os.path.dirname(HERE), 'work', 'music', NAME)
KIND['tri'] = ('Triangle', 'metal.triangle', ('percussion', 3, 0), None); PERC['tri'] = 81
KIND['sd'] = ('Snare Drum', 'drum.snare-drum', ('percussion', 3, 0), None); PERC['sd'] = 38
# loudness of each stem before the bus; target = the main loop's in the file, final_gain = the brass layer's trim
# ride: (from bar, dB) steps, where a solo instrument has to hold its own against a section
MIX = {'main': {'tune': -18, 'under': -18.5, 'perc': -33}, 'final': {'brass': -22, 'drums': -29}, 'lead': 'tune', 'target': -15.1, 'final_gain': -2.8,
       'width': {'tune': .3, 'under': .5, 'perc': .6, 'brass': .45, 'drums': .6},
       'ride': {'tune': [(1, 5), (9, 1), (17, 0), (33, 6.5), (41, 0)], 'under': [(1, 2.5), (9, 0), (33, 2.5), (41, 0)]}}
PCS = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def n(s):
    m = re.fullmatch(r'([A-G])(#|b)?(-?\d)', s)
    return 12 * (int(m[3]) + 1) + PCS[m[1]] + {'#': 1, 'b': -1, None: 0}[m[2]]


def T(bar, beat=1): return (LEAD + bar - 1) * 3 + beat - 1


# chord tones and the bass note of every bar; bar 16 turns to F7 on its second beat
CH = {'Gm': 'G Bb D', 'D7': 'D F# A C', 'Cm': 'C Eb G', 'Eb': 'Eb G Bb', 'Bb': 'Bb D F', 'F7': 'F A C Eb', 'C7': 'C E G Bb', 'Bb7': 'Bb D F Ab',
      'Eo': 'E G Bb Db', 'Ao': 'A C Eb G', 'Bo': 'B D F Ab', 'A7': 'A C# E G'}
CHART = ('Gm:G2 Gm:D2 D7:A2 Gm:G2 Cm:C3 Gm:Bb2 D7:D3 Gm:G2 '
         'Gm:G2 Gm:D2 D7:A2 Gm:G2 Eb:Eb3 Cm:C3 D7:D3 Gm:G2 '
         'Bb:Bb2 F7:C3 Bb:D3 Gm:G2 Eb:Eb3 Bb:D3 C7:C3 F7:F2 '
         'Bb:Bb2 F7:C3 Bb7:D3 Eb:Eb3 Cm:C3 Ao:A2 Gm:D3 D7:D3 '
         'Gm:G2 D7:F#2 Eo:E2 Ao:Eb2 D7:D2 Bo:B2 Cm:C3 D7:D3 '
         'Gm:G2 Gm:D2 D7:A2 Gm:G2 Cm:C3 Gm:Bb2 A7:A2 D7:D3').split()
CHART = [c.split(':') for c in CHART]; assert len(CHART) == BARS


def tones(sym): return {(n(x + '4')) % 12 for x in CH[sym].split()}


def voicing(sym, center, k=3):
    """k chord tones closest to a pitch, low to high"""
    c = sorted((p for p in range(center - 9, center + 10) if p % 12 in tones(sym)), key=lambda p: (abs(p - center), p))
    return sorted(c[:k])


# ---------------------------------------------------------------- the tune: one string per bar, 'pitch:beats', r = rest, ' = short
HOOK = ['D5:1.5 C#5:.5 D5:1', 'G5:1.5 F#5:.5 G5:1', "A5:.5' F#5:.5' Eb5:.5' C5:.5' A4:1", 'Bb4:2 r:1']
A1 = HOOK + ['Eb5:1.5 D5:.5 Eb5:1', 'D5:1.5 C#5:.5 D5:1', "C5:1' Bb4:1' A4:1'", "G4:1 r:2"]
A2 = HOOK + ['G5:1.5 F#5:.5 G5:1', 'Eb5:1.5 D5:.5 Eb5:1', "D5:.5' Eb5:.5' D5:.5' C5:.5' A4:.5' F#4:.5'", 'G4:1 A4:.5 Bb4:.5 C5:.5 Eb5:.5']
B1 = ['F5:2 D5:1', 'Eb5:2 C5:1', 'D5:1 Eb5:1 F5:1', "G5:2 r:.5 D5:.5'", 'G5:2 Eb5:1', 'F5:2 D5:1', 'E5:1 G5:1 E5:1', 'F5:2 r:1']
B2 = ['F5:2 D5:1', 'Eb5:2 C5:1', 'D5:1 F5:1 Ab5:1', 'G5:3', 'G5:1.5 F#5:.5 G5:1', 'Eb5:1.5 D5:.5 Eb5:1', "D5:1' Bb4:1' G4:1'", "A4:1' r:2"]
C = ["G4:1' F#4:.5 G4:.5 Bb4:1'", "A4:1' G#4:.5 A4:.5 C5:1'", "Bb4:1' A4:.5 Bb4:.5 Db5:1'", 'C5:2 r:1',
     "C5:1' B4:.5 C5:.5 Eb5:1'", "D5:1' C#5:.5 D5:.5 F5:1'", "Eb5:1' D5:.5 Eb5:.5 G5:1'", 'F#5:2 r:1']
A3 = HOOK + ['Eb5:1.5 D5:.5 Eb5:1', 'D5:1.5 C#5:.5 D5:1', 'C#5:1 E5:1 G5:1', "F#5:1 Eb5:.5' C5:.5' A4:.5' C5:.5'"]


class Desk:
    """one player: remembers dynamic and technique, so marks are written only where they change"""
    def __init__(self, kind): self.p = Part(kind); self.dyn = self.tech = None
    def add(self, t, d, ps, dyn=None, tech=None, **a):
        if dyn and dyn != self.dyn: a['dyn'] = self.dyn = dyn
        if tech and tech != self.tech: a['tech'] = self.tech = tech
        self.p.add(t, d, ps, **a)
    def line(self, bar, bars, shift=0, dyn=None, tech=None, art=()):
        """bars of tune from a bar on"""
        for i, txt in enumerate(bars):
            t = T(bar + i)
            for tok in txt.split():
                p, d = tok.split(':'); short = d.endswith("'"); d = float(d.rstrip("'"))
                if p != 'r': self.add(t, d, [n(p) + shift], dyn, tech, art=list(art) + (['staccato'] if short else []))
                t += d
            assert abs(t - T(bar + i + 1)) < 1e-6, (bar + i, txt)


def build():
    """stem name -> {player: Desk}"""
    mk = lambda *ks: {k: Desk(re.sub(r'_.*', '', k)) for k in ks}
    M = mk('ob', 'fl', 'cl', 'bn', 'vn1', 'vc')                         # the tune
    S = mk('fl', 'cl', 'vn1', 'vn2', 'va', 'vc', 'cb')                  # everything under it
    D = mk('tri', 'sd', 'timp')
    F = mk('tpt', 'hn', 'hn_2', 'tbn', 'tbn_2', 'tba')                  # final lap
    G = mk('timp', 'sd', 'cym')

    # ---- tune
    M['ob'].line(1, A1, dyn='f'); M['cl'].line(5, A1[4:], shift=-12, dyn='mf')
    M['ob'].line(9, A2, dyn='f'); M['vn1'].line(9, A2, dyn='mf', tech='arco')
    M['vn1'].line(17, B1 + B2, dyn='f', tech='arco'); M['vc'].line(17, B1 + B2, shift=-12, dyn='f', tech='arco')
    M['fl'].line(25, B2, dyn='mf')
    M['cl'].line(33, C, dyn='mf'); M['bn'].line(33, C, shift=-12, dyn='mf'); M['ob'].line(37, C[4:], dyn='mf')
    M['ob'].line(41, A3, dyn='f'); M['vn1'].line(41, A3, dyn='f'); M['cl'].line(41, A3, shift=-12, dyn='f')

    # ---- bass, afterbeats
    for b in range(1, BARS + 1):
        sym, bs = CHART[b - 1]; lo = n(bs); hi = lo if lo >= 45 else lo + 12
        part_B, part_C = 17 <= b <= 32, 33 <= b <= 40
        S['cb'].add(T(b), 1, [lo], 'mf', 'pizz.')                        # low note on one; the cellos an octave up, where a phone can hear it
        S['vc'].add(T(b), 1, [hi], 'mf', 'pizz.')
        if part_B and b not in (24, 32): S['vc'].add(T(b, 3), 1, [min((p for p in range(hi - 7, hi + 8) if p % 12 in tones(sym) and p != hi), key=lambda p: abs(p - hi - 5))], 'mf', 'pizz.')
        for beat in ((1.5, 2.5, 3.5) if part_C else (2, 3)):
            if part_C and b in (36, 40) and beat > 2: continue           # the breath held at the end of each climb
            v = voicing('F7' if b == 16 else sym, 62 if not part_C else 60)
            d = .5
            dyn, tech = ('mf', 'arco') if (part_B or b >= 41) else ('mf', 'pizz.')
            art = ['staccato'] if tech == 'arco' else []
            S['va'].add(T(b, beat), d, [v[0]], dyn, tech, art=art); S['vn2'].add(T(b, beat), d, v[1:], dyn, tech, art=art)

    # ---- chatter: clarinet quavers under the repeat, violas' work doubled at the end
    for b in list(range(9, 16)) + list(range(41, 48)):
        v = voicing(CHART[b - 1][0], 64, 4)
        for i, k in enumerate((0, 1, 2, 3, 2, 1)): S['cl' if b < 17 else 'fl'].add(T(b) + i / 2, .5, [v[k] + (0 if b < 17 else 12 if v[k] < 60 else 0)], 'p' if b < 17 else 'mp', art=['staccato'])
    # ---- little answers in the gaps of the tune
    for b in (4, 12): S['fl'].line(b, ["r:1 G5:.5' F#5:.5' G5:1'"], dyn='mf')
    S['fl'].line(24, ['r:1 A4:.5 C5:.5 Eb5:.5 A5:.5'], dyn='mf'); S['cl'].line(24, ['r:1 F4:.5 A4:.5 C5:.5 Eb5:.5'], dyn='mf')
    S['cl'].line(28, ['r:1 Bb4:.5 Eb5:.5 G5:.5 Eb5:.5'], dyn='mf')
    for b in (20,): S['cl'].line(b, ["r:1 Bb4:.5 D5:.5 Bb4:1'"], dyn='mf')
    S['fl'].line(36, ["r:2 Eb5:.5' A5:.5'"], dyn='mf')
    for b in range(37, 41):                                               # the violins' nerves
        S['vn1'].add(T(b), 3 if b < 40 else 2, [voicing(CHART[b - 1][0], 70, 1)[0]], ['pp', 'pp', 'p', 'mp'][b - 37], 'arco', trem=3)
    # ---- a light touch of percussion
    for b in range(1, BARS + 1):
        if 33 <= b <= 40:
            if b in (33, 37): D['tri'].add(T(b), 1, [60], 'p')
            continue
        if b in (1, 5, 9, 13, 17, 21, 25, 29, 41, 45): D['tri'].add(T(b), 1, [60], 'mp')
        for beat in (2, 3): D['sd'].add(T(b, beat), .5, [60], 'p')
    for b in range(17, 32): D['timp'].add(T(b), 1, [n({'Bb': 'Bb2', 'F7': 'F2', 'Gm': 'G2', 'Eb': 'Bb2', 'C7': 'C3', 'Bb7': 'Bb2', 'Cm': 'C3', 'Ao': 'A2', 'D7': 'D3'}[CHART[b - 1][0]])], 'p')

    # ---- the final lap's brass
    for b in range(1, BARS + 1):
        sym, bs = CHART[b - 1]; lo = n(bs); F['tba'].add(T(b), 1, [lo if lo >= 40 else lo + 12], 'mf', art=['staccato'])
        if 33 <= b <= 40: continue
        v = voicing('F7' if b == 16 else sym, 60)
        for beat in (2, 3):
            F['hn'].add(T(b, beat), .5, [v[2]], 'mf', art=['staccato']); F['hn_2'].add(T(b, beat), .5, [v[1]], 'mf', art=['staccato'])
    fan = ["r:1 D5:.5' D5:.5' D5:1'"]
    F['tpt'].line(4, fan, dyn='f'); F['tpt'].line(8, ["r:1 G4:.5' Bb4:.5' D5:1'"], dyn='f'); F['tpt'].line(12, fan, dyn='f')
    F['tpt'].line(13, ['Eb4:1.5 D4:.5 Eb4:1', 'G4:1.5 F#4:.5 G4:1', "F#4:1' A4:1' C5:1'", "Bb4:1 r:1 A4:1"], dyn='mf')
    F['tbn'].line(1, ['Bb3:3', 'D4:3', 'C4:3', "Bb3:1 r:2", 'C4:3', 'Bb3:3', "A3:1' G3:1' F#3:1'", "G3:1' r:2",
                      'Bb3:3', 'D4:3', 'C4:3', 'Bb3:1 r:2', 'Bb3:3', 'C4:3', "C4:1' A3:1' F#3:1'", 'G3:1 r:2'], dyn='mf')
    F['tbn'].line(17, B1 + B2, shift=-12, dyn='f')
    F['tpt'].line(20, ["r:1 D4:.5' G4:.5' Bb4:1'"], dyn='f'); F['tpt'].line(24, ["C5:1' C5:.5' C5:.5' C5:1'"], dyn='f')
    F['tpt'].line(25, ['D5:2 Bb4:1', 'C5:2 A4:1', 'Bb4:1 D5:1 F5:1', "Eb5:1 Eb5:.5' Eb5:.5' Eb5:1'", 'Eb5:3', 'C5:3', "Bb4:1' G4:1' D4:1'", "F#4:1' F#4:1' F#4:1'"], dyn='f')
    for i, b in enumerate(range(33, 41)):                                 # held horns, one notch louder each bar
        v = voicing(CHART[b - 1][0], 58 + i // 2, 2); d = 3 if b not in (36, 40) else 2
        dyn = ['p', 'p', 'mp', 'mp', 'mp', 'mf', 'mf', 'f'][i]
        F['hn'].add(T(b), d, [v[1]], dyn); F['hn_2'].add(T(b), d, [v[0]], dyn)
    F['tpt'].line(39, ["r:2 G4:.5' G4:.5'", "A4:1' A4:1' r:1"], dyn='f')
    F['tpt'].line(41, HOOK[:3] + fan + ['G4:1.5 F#4:.5 G4:1', 'Bb4:1.5 A4:.5 Bb4:1', 'A4:1 C#5:1 E5:1', "D5:1 D5:.5' D5:.5' D5:1'"], dyn='f')
    F['tbn'].line(41, ['Bb3:3', 'D4:3', 'C4:3', 'Bb3:1 r:2', 'Eb4:3', 'D4:3', 'C#4:3', 'C4:3'], dyn='f')
    F['tbn_2'].line(41, ['G3:3', 'Bb3:3', 'F#3:3', 'G3:1 r:2', 'C4:3', 'G3:3', 'G3:3', 'F#3:3'], dyn='mf')
    for b in range(1, BARS + 1):
        if 33 <= b <= 38: continue
        root = {'Gm': 'G2', 'D7': 'D3', 'Cm': 'C3', 'Eb': 'Bb2', 'Bb': 'Bb2', 'F7': 'F2', 'C7': 'C3', 'Bb7': 'Bb2', 'Ao': 'A2', 'A7': 'A2'}[CHART[b - 1][0]]
        if b == 40: G['timp'].add(T(b), 2, [n('D3')], 'mf', trem=3); G['sd'].add(T(b), 2, [60], 'mf', trem=3); continue
        G['timp'].add(T(b), 1, [n(root)], 'mf')
        if b % 4 == 0 and b != 40: G['sd'].line(b, ["C4:1 C4:.5 C4:.5 C4:1"], dyn='mf')
        elif b != 39: G['sd'].add(T(b), .5, [60], 'mp')
    for b in (1, 9, 17, 25, 41): G['cym'].add(T(b), 3, [60], 'mf')
    return {'tune': M, 'under': S, 'perc': D, 'brass': F, 'drums': G}


def score(desks):
    ps = [d.p for d in desks.values() if d.p.events]
    return Score('Opening Night', [(3, 4)] * (LEAD + BARS + 2), [(0, BPM)], ps, flats=True)


def validate(st):
    bad = []
    for s, desks in st.items():
        for k, d in desks.items():
            e = sorted(d.p.events, key=lambda e: e.start)
            bad += [(s, k, float(a.start)) for a, b in zip(e, e[1:]) if b.start < a.start + a.dur]
            bad += [(s, k, 'end', float(x.start)) for x in e if x.start < T(1) or x.start + x.dur > T(BARS + 1)]
    return bad


def clashes(st):
    """long notes a half step from a chord tone and outside the chord (the ear's 'wrong note' list)"""
    out = []
    for s, desks in st.items():
        for k, d in desks.items():
            if d.p.kind in PERC: continue
            for e in d.p.events:
                b = int(e.start // 3) - LEAD; sym = 'F7' if b == 15 and e.start % 3 >= 1 else CHART[b][0]
                if e.dur >= 1:
                    out += [(s, k, b + 1, float(e.start % 3) + 1, p, sym) for p in e.pitches if p % 12 not in tones(sym)]
    return out


def missing(st):
    import mido
    out = []
    for s, desks in st.items():
        exp, got = [], []
        for d in desks.values():
            exp += [(float(e.start) * 60 / BPM, PERC.get(d.p.kind, p)) for e in d.p.events if not e.attrs.get('trem') for p in e.pitches]
        t = 0
        for m in mido.MidiFile(os.path.join(OUT, s + '.mid')):
            t += m.time
            if m.type == 'note_on' and m.velocity: got.append((t, m.note))
        for t, p in sorted(exp):
            k = next((g for g in got if g[1] == p and abs(g[0] - t) < .03), None)
            if k: got.remove(k)
            else: out.append((s, round(t, 2), p))
        print(f'  {s}: {len(exp)} notes written')
    return out


if __name__ == '__main__':
    st = build(); bad = validate(st)
    print('overlaps / out of range:', bad)
    print('long notes outside the chord:', clashes(st))
    tune = [p for d in st['tune'].values() for e in d.p.events for p in e.pitches]
    print('tune range', min(tune), max(tune), '| loop', round(LOOP, 6), 's')
    assert not bad
    if '--render' in sys.argv:                              # --render tune,under: only these stems
        only = sys.argv[sys.argv.index('--render') + 1:][:1]; only = only[0].split(',') if only and only[0][0] != '-' else list(st)
        for s, desks in ((s, d) for s, d in st.items() if s in only): rx.render(score(desks), OUT, s); print('rendered', s, flush=True)
    if '--render' in sys.argv or '--check' in sys.argv:
        m = missing(st); print('notes missing from the render:', len(m), m[:12])
    if '--mix' in sys.argv:
        import musemix; musemix.run(sys.modules['__main__'])
