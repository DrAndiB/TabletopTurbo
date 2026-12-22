"""Compare recorded hits (samples.js HITS) with the synthesised ones they replace, rendered offline in the game's own mix.

usage: python hit_levels.py [world] [material,material|-]      (game served at TT_BASE; '-' = only the world's landing and skid)
Per material and impact strength: loudness (ear-weighted energy of the hit, dB) old and new, the difference, and the peaks.
Then the skid, a pile-up (many hits at once) and the delay from the call to the sound."""
import asyncio, base64, json, os, sys, numpy as np
from scipy.signal import butter, sosfilt
from playwright.async_api import async_playwright
BASE = os.environ.get('TT_BASE', 'http://localhost:8123/'); WORLD = sys.argv[1] if len(sys.argv) > 1 else 'breakfast'; SR = 44100
JS = r"""
async ({ world, old, shots, sec, slip }) => {
  const { Sound } = await import('/js/audio.js'); const { WORLDS } = await import('/js/samples.js');
  const ctx = new OfflineAudioContext(2, Math.round(44100 * sec), 44100), s = new Sound();
  s.musicOn = false; s.old = old; s.want = [world, 'sports']; s.attach(ctx); await s.lib.preload(world, 'sports', 60);
  const land = WORLDS[world].hits.land;
  if (slip) { s.createEngines(1, 'sports'); s.lib.get = ((g) => (k) => g.call(s.lib, k))(s.lib.get); }
  const by = new Map();
  for (const [t, key, str] of shots) { const q = Math.round(t * 44100 / 128) * 128 / 44100; if (!by.has(q)) by.set(q, []); by.get(q).push([key, str]); }
  if (slip) for (let k = 1; k / 30 < sec - 0.1; k++) by.set(Math.round(k / 30 * 44100 / 128) * 128 / 44100, []);
  for (const [t, L] of by) ctx.suspend(t).then(() => {
    // as game.js does it: bump (car and object hits at 0.8), and a crunch on top above 24
    for (const [key, str] of L) {
      if (key === 'land') { s.land(str, 0); continue; }
      const car = key === 'car', obj = key === 'sugar';
      s.bump(car || obj ? str * 0.8 : str, 0, car ? 'car' : null, car ? null : key);
      if (str > 24) s.crunch(str, 0, key);
    }
    if (slip) { s.updateEngine(0, 0.8, 0.3, slip, 0, 1); s.engines[0].g.disconnect(); }
    ctx.resume();
  });
  const b = await ctx.startRendering(), d = b.getChannelData(0), o = new Float32Array(d.length); o.set(d);
  const u = new Uint8Array(o.buffer); let r = ''; for (let i = 0; i < u.length; i += 0x8000) r += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000));
  return btoa(r);
}"""
def ear(x):
    y = sosfilt(butter(2, 60, 'highpass', fs=SR, output='sos'), x); return y + 0.58 * sosfilt(butter(1, 1500, 'highpass', fs=SR, output='sos'), y)
def phone(x): return sosfilt(butter(4, 350, 'highpass', fs=SR, output='sos'), x)
def db(v): return 10 * np.log10(v + 1e-14)
async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        except Exception: b = await p.chromium.launch(channel='msedge', args=['--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(); pg.set_default_timeout(300000); pg.on('pageerror', lambda e: print('PAGEERROR', e))
        await pg.goto(BASE + 'fonts/LICENSE-rubik.txt'); await pg.evaluate('document.title')
        async def go(**k): return np.frombuffer(base64.b64decode(await pg.evaluate(JS, dict(world=WORLD, slip=0, **k) if 'slip' not in k else dict(world=WORLD, **k))), np.float32).astype(float)
        print('material strength |  loudness old   new  diff | on a phone diff |  peak old   new')
        S = {'ceramic': (10, 22, 37, 60), 'glass': (10, 22, 37, 60), 'metal': (10, 22, 37, 60), 'soft': (10, 22, 37, 60), 'sugar': (7, 14, 25), 'car': (7, 11, 15, 23), 'land': (34, 42, 60),
             **{k: (10, 22, 37, 60) for k in ('wood', 'stone', 'plastic', 'paper', 'rubber')}, 'ball': (7, 14, 25)}
        if len(sys.argv) > 2: S = {k: v for k, v in S.items() if k == 'land' or k in sys.argv[2].split(',')}
        tot = {}
        for key, strs in S.items():
            for st in strs:
                N = 12; shots = [[.1 + i * .6, key, st] for i in range(N)]; R = []
                for old in (True, False):
                    x = await go(old=old, shots=shots, sec=.6 * N + .2); seg = [x[int((.09 + i * .6) * SR):int((.68 + i * .6) * SR)] for i in range(N)]
                    R.append((db(np.mean([(ear(q) ** 2).sum() / SR for q in seg])), db(np.mean([(ear(phone(q)) ** 2).sum() / SR for q in seg])), 2 * db(np.abs(x).max()) , seg))
                o, n = R; tot.setdefault(key, []).append(n[0] - o[0])
                print(f'{key:9s} {st:4d}     | {o[0]:9.1f} {n[0]:7.1f} {n[0]-o[0]:+5.1f} | {n[1]-o[1]:+10.1f}      | {o[2]:8.1f} {n[2]:6.1f}')
            print(f'   {key}: mean difference {np.mean(tot[key]):+.1f} dB -> multiply gain by {10 ** (-np.mean(tot[key]) / 20):.2f}')
        for sl in (14, 22, 32):
            o, n = [(await go(old=k, shots=[], sec=3, slip=sl))[SR:] for k in (True, False)]
            L = [db((ear(q) ** 2).mean()) for q in (o, n)]; print(f'skid at slip {sl}: old {L[0]:.1f}  new {L[1]:.1f}  diff {L[1]-L[0]:+.1f} dB')
        pile = [[.2 + .013 * i, k, 60] for i, k in enumerate(['ceramic', 'car', 'glass', 'car', 'metal', 'soft', 'sugar', 'car', 'land', 'ceramic', 'metal', 'car', 'glass', 'soft'] * 2)]
        for old in (True, False): x = await go(old=old, shots=pile, sec=1.5); print('pile-up of 28 hard hits in 0.36 s,', 'old' if old else 'new', f'peak {2 * db(np.abs(x).max()):.1f} dBFS')
        d = []
        for key in S:
            x = await go(old=False, shots=[[.3, key, 40]], sec=.8); q = round(.3 * SR / 128) * 128; a = np.abs(x); d.append((key, round((np.flatnonzero(a > a.max() * .1)[0] - q) / SR * 1000, 1)))
        print('delay from the call to the sound (ms, about 6 of it is the look-ahead of the master compressor):', d)
        await b.close()
asyncio.run(main())
