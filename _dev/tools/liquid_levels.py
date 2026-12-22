"""How loud is driving through a liquid, next to the player's own engine and to crashes? Rendered offline in the game's own mix.
usage: python liquid_levels.py [name,name]      (game served at TT_BASE)
Each liquid is crossed 6 times with the speeds measured in races (liquid_probe.py). Levels are ear-weighted, the loudest eighth of a
second, as a phone speaker plays them (nothing below 350 Hz), relative to the engine at the same moment; `clearest`: the
band in which it stands out most from the engine (a twentieth of a second): well above 0 means it is heard, however quiet it is overall. Also: a rival, four cars at once, no recordings, an unknown name, paused."""
import asyncio, base64, os, sys, numpy as np
from scipy.signal import butter, sosfilt
from playwright.async_api import async_playwright
BASE = os.environ.get('TT_BASE', 'http://localhost:8123/'); SR = 44100; N = 6; GAP = 2.4
RUN = {'jam': ('breakfast', 'sports', 24, 10, 1.08), 'honey': ('breakfast', 'sports', 45, 10, 1.24), 'milk': ('breakfast', 'sports', 47, 42, 1.0), 'water': ('rooftop', 'drifter', 49, 44, .075), 'water+': ('rooftop', 'drifter', 47, 44, .8)}  # (water+: a long puddle, for the spray)
JS = r"""
async ({ name, world, veh, v0, v1, dur, what, cars, human, N, GAP, missing, hits, pause }) => {
  const { Sound } = await import('/js/audio.js'); const sec = N * GAP + 0.3, sr = 44100, ctx = new OfflineAudioContext(2, sr * sec, sr), s = new Sound();
  s.musicOn = false; s.want = [world, veh]; s.setLiquids([name, 'lava']); s.attach(ctx); await s.lib.preload(world, veh, 60); for (const p of [...s.lib.pending.values()]) await p;
  if (missing) { const g = s.lib.get.bind(s.lib); s.lib.get = (k) => (k.includes('liquid') ? null : g(k)); }
  s.createEngines(4, veh); if (what === 'liquid') for (const e of s.engines) { e.g.disconnect(); e.skg.disconnect(); if (e.skrG) e.skrG.disconnect(); }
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
        for name in (sys.argv[1].split(',') if len(sys.argv) > 1 else RUN):
            w, veh, v0, v1, dur = RUN[name]
            key, name = name, name.rstrip('+')
            async def go(**k):
                r = await pg.evaluate(JS, dict(name=k.pop('name', name), world=w, veh=veh, v0=v0, v1=v1, dur=dur, N=N, GAP=GAP, missing=False, hits=0, pause=0, **{**dict(cars=1, human=True, what='liquid'), **k}) if not {'missing', 'hits', 'pause'} & set(k) else
                    dict(name=name, world=w, veh=veh, v0=v0, v1=v1, dur=dur, N=N, GAP=GAP, **{**dict(cars=1, human=True, what='liquid', missing=False, hits=0, pause=0), **k}))
                return np.frombuffer(base64.b64decode(r['a']), np.float32).astype(float), r['st']
            eng, _ = await go(what='engine'); liq, st = await go(); riv, _ = await go(human=False); four, s4 = await go(cars=4)
            c22, _ = await go(hits=22); c37, _ = await go(hits=37)
            P = {'in': (0, .3)} | ({'roll': (.4, dur)} if dur > .6 else {}) | {'out': (dur, dur + .55)}
            print(f'\n{key}: engine {np.mean(parts(ear(phone(eng)), (0, dur + .1), fast)):.1f} dB, light crash {np.mean(parts(ear(phone(c22)), (0, .4), fast)):.1f}, crash {np.mean(parts(ear(phone(c37)), (0, .4), fast)):.1f}   takes {st["takes"]}')
            for k, r in P.items():
                E = np.mean(parts(ear(phone(eng)), r, fast)); L = parts(ear(phone(liq)), r, fast); T, (lo, hi) = max((np.mean(parts(band(*q)(liq), r, lambda x: fast(x, .05))) - np.mean(parts(band(*q)(eng), r, lambda x: fast(x, .05))), q) for q in BANDS); R = np.mean(parts(ear(phone(riv)), r, fast))
                full = np.mean(parts(ear(liq), r, fast)); print(f'  {k:4s} {np.mean(L):6.1f} dB (takes {min(L):.1f}..{max(L):.1f}), to the engine {np.mean(L) - E:+5.1f}, clearest {T:+5.1f} at {lo}-{hi} Hz; rival {R - np.mean(L):+5.1f} to the player; phone loses {full - np.mean(L):.1f}')
            q = np.mean(parts(ear(phone(four)), (0, dur + .5), fast)) - np.mean(parts(ear(phone(liq)), (0, dur + .5), fast)); print(f'  four cars at once: {q:+.1f} dB to one, at most {s4["most"]} takes and {s4["loops"]} loops; peak {20 * np.log10(np.abs(four).max()):.1f} dB, errors {st["errors"] + s4["errors"]}')
            m, sm = await go(missing=True); u, su = await go(name='lava'); t = .3 + GAP + min(.4, dur * .5); z, _ = await go(pause=t)
            print(f'  no recording: {np.mean(parts(ear(phone(m)), (0, .3), fast)):.1f} dB going in, {sm["takes"]} takes; unknown name: peak {np.abs(u).max():.5f}, errors {su["errors"]}; paused at {t:.2f} s: after 0.4 s peak {np.abs(z[int((t + .4) * SR):]).max():.5f}')
        await b.close()
if __name__ == '__main__': asyncio.run(main())
