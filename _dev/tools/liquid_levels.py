"""How loud is driving through a liquid, next to the player's own engine and to crashes? Rendered offline in the game's own mix.
usage: python liquid_levels.py [name,name | all] [quick]      (game served at TT_BASE; quick: only the first part)
Each liquid is crossed 6 times with the speeds measured in races (liquid_probe.py). Levels are ear-weighted, the loudest eighth of a
second, as a phone speaker plays them (nothing below 350 Hz), relative to the engine at the same moment; `clearest`: the
band in which it stands out most from the engine (a twentieth of a second): well above 0 means it is heard, however quiet it is overall. Also: a rival, four cars at once, no recordings, an unknown name, paused."""
import asyncio, base64, os, sys, numpy as np
from scipy.signal import butter, sosfilt
from playwright.async_api import async_playwright
BASE = os.environ.get('TT_BASE', 'http://localhost:8123/'); SR = 44100; N = 6; GAP = 2.4
# (world, vehicle, speed in, speed out, seconds inside). name@: the same liquid on another table; name+: a long puddle, for the spray
RUN = {'jam': ('breakfast', 'sports', 24, 10, 1.08), 'honey': ('breakfast', 'sports', 45, 10, 1.24), 'milk': ('breakfast', 'sports', 47, 42, 1.0), 'water': ('rooftop', 'drifter', 49, 44, .075), 'water+': ('rooftop', 'drifter', 47, 44, .8),
       'mud': ('garden', 'truck', 43, 10, 1.2), 'mud@castle': ('castle', 'rally', 46, 14, .75), 'mud@railway': ('railway', 'sports', 37, 16, .23), 'mud@giza': ('giza', 'buggy', 46, 12, .8), 'slime': ('toybox', 'monster', 44, 10, 1.37), 'slime@chemlab': ('chemlab', 'rally', 46, 20, .3),
       'glue': ('desk', 'formula', 51, 12, .82), 'glue@grund': ('grund', 'rally', 32, 12, .7), 'cocoa': ('gingerbread', 'snowmobile', 45, 10, 1.02), 'syrup': ('fouer', 'bumper', 40, 12, .65), 'paint': ('workshop', 'rally', 46, 11, .82),
       'cola': ('pool', 'sports', 47, 14, .7), 'wasabi': ('sushi', 'formula', 51, 12, .73), 'tar': ('dino', 'truck', 41, 11, .73), 'coffee': ('boardroom', 'suv', 46, 15, .65), 'coffee@oldtown': ('oldtown', 'formula', 51, 35, .25),
       'oil': ('watchmaker', 'sports', 39, 25, .63), 'oil@workshop': ('workshop', 'rally', 46, 25, .53), 'oil@bowling': ('bowling', 'drifter', 54, 43, .1), 'wine': ('moselle', 'truck', 43, 27, .3), 'wine@fouer': ('fouer', 'bumper', 40, 25, .4), 'butter': ('butter', 'drifter', 47, 42, .15),
       'wax': ('dollhouse', 'truck', 44, 36, .12), 'potion': ('dollhouse', 'truck', 45, 30, .25), 'suds': ('bathroom', 'hover', 31, 26, .62), 'lather': ('bathroom', 'hover', 45, 27, .62), 'acid': ('chemlab', 'rally', 46, 25, .4), 'ink': ('desk', 'formula', 50, 41, .2),
       'soy': ('sushi', 'formula', 51, 28, .4), 'cocktail': ('vinyl', 'hover', 45, 28, .45), 'fakeblood': ('stage', 'rally', 46, 29, .3), 'vinegar': ('volcano', 'monster', 44, 28, .4), 'coolant': ('robot', 'formula', 37, 25, .55), 'lake': ('dino', 'truck', 43, 25, .8)}
# the level to aim at: the mean of the four liquids that were approved by ear. Bassy engines (rally, suv, monster) play up to 14 dB
# quieter on a phone and cover less, so there a little less will do; up to 1.5 dB more where a liquid does not reach `clearest` HEARD
def run(key): return RUN.get(key) or (*RUN[key.rstrip('+')][:4], .8)
WANT = {'in': -27.5, 'roll': -32.1, 'out': -30.5}; HEARD = {'in': 4, 'roll': 1, 'out': 3}
def wish(k, eng, lev, clear):
    """gain factor that brings part k from level `lev` to the aim, next to an engine at `eng` dB"""
    d = WANT[k] + min(1, max(-3.5, (eng + 25) * .3)) - lev; return 10 ** ((d + min(1.5, max(0, HEARD[k] - clear - d))) / 20)
JS = r"""
async ({ name, world, veh, v0, v1, dur, what, cars, human, N, GAP, missing, hits, pause }) => {
  const { Sound } = await import('/js/audio.js'); const sec = N * GAP + 0.3, sr = 44100, ctx = new OfflineAudioContext(2, sr * sec, sr), s = new Sound();
  s.musicOn = false; s.want = [world, veh]; s.setLiquids([name, 'lava']); s.attach(ctx); await s.lib.preload(world, veh, 60); for (const p of [...s.lib.pending.values()]) await p;
  if (missing) { const g = s.lib.get.bind(s.lib); s.lib.get = (k) => (k.includes('liquid') ? null : g(k)); }
  s.createEngines(4, veh); if (what === 'liquid') for (const e of s.engines) { e.g.disconnect(); e.skg.disconnect(); if (e.crk) e.crk.disconnect(); if (e.skrG) e.skrG.disconnect(); }
  const st = { most: 0, loops: 0, takes: 0, errors: [] }, pt = s.playTake.bind(s); s.playTake = (...a) => { st.takes++; return pt(...a); };
  const was = [0, 0, 0, 0], q = (t) => Math.round(t * sr / 128) * 128 / sr, off = [0, 0.05, 0.11, 0.2];
  if (hits) for (let i = 0; i < N; i++) ctx.suspend(q(0.3 + i * GAP)).then(() => { s.bump(hits, 0, null, 'metal'); if (hits > 24) s.crunch(hits, 0, 'metal'); ctx.resume(); });
  else for (let k = 1; k / 60 < sec - 0.1; k++) ctx.suspend(q(k / 60 + 0.001)).then(() => {
    const t = ctx.currentTime;
    try { for (let c = 0; c < cars; c++) {
      const T = t - 0.3 - off[c], i = Math.floor(T / GAP), x = T - i * GAP, inside = T > 0 && i < N && x < dur, v = v0 + (v1 - v0) * (T > 0 ? Math.min(1, x / dur) : 0), hu = human && c === 0;
      s.updateEngine(c, v / 47, 1, 0, 0, what === 'liquid' ? 1 : hu ? 1 : 0.55);
      if (what !== 'engine') { if (inside !== !!was[c]) { was[c] = inside; s.liquid(name, inside ? 'in' : 'out', v, 0, hu); } s.updateLiquid(c, inside ? name : null, v, 0, 1, hu); }
      if (pause && t > pause && !s.held) s.setPaused(true);
    } } catch (e) { if (st.errors.length < 3) st.errors.push(String(e)); }
    st.most = Math.max(st.most, s.wades.length); st.loops = Math.max(st.loops, s.engines.filter((e) => e.wade && e.wade.s).length); ctx.resume();
  });
  const b = await ctx.startRendering(), d = b.getChannelData(0), u = new Uint8Array(d.slice().buffer); let r = ''; for (let i = 0; i < u.length; i += 0x8000) r += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000));
  return { a: btoa(r), st };
}"""
F = lambda n, f, k, x: sosfilt(butter(n, f, k, fs=SR, output='sos'), x)
def ear(x): return x + .58 * F(1, 1500, 'highpass', x)
def phone(x): return F(4, 350, 'highpass', x)
BANDS = ((400, 800), (800, 1600), (1600, 3200), (3200, 6400), (6400, 11000))
def band(lo, hi): return lambda x: F(4, [lo, hi], 'bandpass', x)
def fast(x, w=.125):
    n = int(w * SR); c = np.cumsum(np.concatenate([[0], x ** 2])); return 10 * np.log10((c[n:] - c[:-n]).max() / n + 1e-14) if len(x) > n else -140
def mean(x): return 10 * np.log10((x ** 2).mean() + 1e-14)
def parts(x, dur, f): return [f(x[int((.3 + i * GAP + a) * SR):int((.3 + i * GAP + b) * SR)]) for i in range(N) for a, b in [dur]]
async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch()
        except Exception: b = await p.chromium.launch(channel='msedge')
        pg = await b.new_page(); pg.set_default_timeout(300000); pg.on('pageerror', lambda e: print('PAGEERROR', e)); await pg.goto(BASE + 'fonts/LICENSE-rubik.txt')
        for name in (sys.argv[1].split(',') if len(sys.argv) > 1 and sys.argv[1] != 'all' else RUN):
            w, veh, v0, v1, dur = run(name)
            key, name = name, name.split('@')[0].rstrip('+')
            async def go(**k):
                r = await pg.evaluate(JS, dict(name=k.pop('name', name), world=w, veh=veh, v0=v0, v1=v1, dur=dur, N=N, GAP=GAP, missing=False, hits=0, pause=0, **{**dict(cars=1, human=True, what='liquid'), **k}) if not {'missing', 'hits', 'pause'} & set(k) else
                    dict(name=name, world=w, veh=veh, v0=v0, v1=v1, dur=dur, N=N, GAP=GAP, **{**dict(cars=1, human=True, what='liquid', missing=False, hits=0, pause=0), **k}))
                return np.frombuffer(base64.b64decode(r['a']), np.float32).astype(float), r['st']
            quick = 'quick' in sys.argv; eng, _ = await go(what='engine'); liq, st = await go(); riv, four, s4, c22, c37 = liq, liq, st, liq, liq
            if not quick: riv, _ = await go(human=False); four, s4 = await go(cars=4); c22, _ = await go(hits=22); c37, _ = await go(hits=37)
            P = {'in': (0, .3)} | ({'roll': (min(.4, dur - .25), dur)} if dur >= .5 else {}) | {'out': (dur, dur + .55)}
            EN = np.mean(parts(ear(phone(eng)), (0, dur + .1), fast)); print(f'\n{key}: engine {EN:.1f} dB, light crash {np.mean(parts(ear(phone(c22)), (0, .4), fast)):.1f}, crash {np.mean(parts(ear(phone(c37)), (0, .4), fast)):.1f}   takes {st["takes"]}')
            for k, r in P.items():
                E = np.mean(parts(ear(phone(eng)), r, fast)); L = parts(ear(phone(liq)), r, fast); T, (lo, hi) = max((np.mean(parts(band(*q)(liq), r, lambda x: fast(x, .05))) - np.mean(parts(band(*q)(eng), r, lambda x: fast(x, .05))), q) for q in BANDS); R = np.mean(parts(ear(phone(riv)), r, fast))
                full = np.mean(parts(ear(liq), r, fast)); print(f'  {k:4s} {np.mean(L):6.1f} dB (takes {min(L):.1f}..{max(L):.1f}), to the engine {np.mean(L) - E:+5.1f} (gain x{wish(k, EN, np.mean(L), T):.2f}), clearest {T:+5.1f} at {lo}-{hi} Hz; rival {R - np.mean(L):+5.1f} to the player; phone loses {full - np.mean(L):.1f}')
            if quick: continue
            q = np.mean(parts(ear(phone(four)), (0, dur + .5), fast)) - np.mean(parts(ear(phone(liq)), (0, dur + .5), fast)); print(f'  four cars at once: {q:+.1f} dB to one, at most {s4["most"]} takes and {s4["loops"]} loops; peak {20 * np.log10(np.abs(four).max()):.1f} dB, errors {st["errors"] + s4["errors"]}')
            m, sm = await go(missing=True); u, su = await go(name='lava'); t = .3 + GAP + min(.4, dur * .5); z, _ = await go(pause=t)
            print(f'  no recording: {np.mean(parts(ear(phone(m)), (0, .3), fast)):.1f} dB going in, {sm["takes"]} takes; unknown name: peak {np.abs(u).max():.5f}, errors {su["errors"]}; paused at {t:.2f} s: after 0.4 s peak {np.abs(z[int((t + .4) * SR):]).max():.5f}')
        await b.close()
if __name__ == '__main__': asyncio.run(main())
