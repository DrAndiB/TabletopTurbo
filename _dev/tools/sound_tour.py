"""A short real race on every table: does the recorded sound play, how loud does it get, does the old/new button work, any page errors?
usage: python sound_tour.py [id,id...] [--sec 14]      (game served at TT_BASE)
Per table: music and background player, engine, skid; recorded hits by material and synthesised noise bursts; peak and loudness
of everything together; the same after a tap on the ?ab=1 button."""
import asyncio, json, os, sys, time
from playwright.async_api import async_playwright
BASE = os.environ.get('TT_BASE', 'http://localhost:8123/')
SEC = float(sys.argv[sys.argv.index('--sec') + 1]) if '--sec' in sys.argv else 14
ONLY = [a for a in sys.argv[1:] if not a.startswith('--') and not a.replace('.', '').isdigit()]; ONLY = ONLY[0].split(',') if ONLY else None
ARGS = ['--autoplay-policy=no-user-gesture-required', '--ignore-gpu-blocklist'] + (['--use-angle=d3d11'] if os.name == 'nt' else [])
WATCH = """() => { const S = __tt.sound; window.__h = { rec: {}, synth: 0, peak: 0, sum: 0, n: 0 };
  const st = S.strike.bind(S), nb = S.noiseBurst.bind(S);
  S.strike = (k, ...a) => { const l = S.strikes[S.strikes.length - 1], r = st(k, ...a), m = S.strikes[S.strikes.length - 1]; if (r && m && m !== l) { __h.rec[k] = (__h.rec[k] || 0) + 1; (__h.at = __h.at || []).push([k, +S.ctx.currentTime.toFixed(2), +m.g.gain.value.toFixed(3)]); } return r; }; // (only hits that really sound) S.noiseBurst = (...a) => { __h.synth++; return nb(...a); };
  const an = S.ctx.createAnalyser(); an.fftSize = 16384; S.master.connect(an); const d = new Float32Array(16384);
  setInterval(() => { an.getFloatTimeDomainData(d); for (const x of d) { const a = Math.abs(x); if (a > __h.peak) __h.peak = a; __h.sum += x * x; } __h.n += d.length; }, 370); }"""
SNAP = """() => { const S = __tt.sound, R = S.race, E = S.engines[0]; const r = { music: R && R.player && R.player.constructor.name, amb: R && R.amb && R.amb.constructor.name, eng: E && E.smp ? 'rec' : 'synth', engDur: E && E.smp ? +E.smp.buffer.duration.toFixed(2) : 0, skid: !!(E && E.skr),
  rec: __h.rec, synth: __h.synth, peak: +(20 * Math.log10(__h.peak + 1e-9)).toFixed(1), rms: +(10 * Math.log10(__h.sum / Math.max(1, __h.n) + 1e-12)).toFixed(1), state: __tt.game.state, btn: document.querySelector('#btn-ab').textContent }; Object.assign(__h, { rec: {}, synth: 0, peak: 0, sum: 0, n: 0 }); return r; }"""
async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch(args=ARGS)
        except Exception: b = await p.chromium.launch(channel='msedge', args=ARGS)
        ctx = await b.new_context(viewport={'width': 900, 'height': 460}); pg = await ctx.new_page(); await pg.goto(BASE + '?quality=low')
        ids = ONLY or await pg.evaluate("import('./js/worlds/index.js').then((m) => m.WORLDS.map((w) => w.id))"); await pg.close(); out = {}; fails = 0
        for w in ids:
            bad = []; pg = await ctx.new_page(); pg.set_default_timeout(120000); pg.on('pageerror', lambda e: bad.append(str(e)[:200]))
            pg.on('console', lambda m: bad.append(m.text[:160]) if m.type in ('error', 'warning') and 'GPU stall' not in m.text and 'favicon' not in m.text and 'WebGL' not in m.text else None)
            try:
                await pg.goto(f'{BASE}?quality=low&world={w}&ab=1'); await pg.wait_for_selector('#screen-title.active'); await pg.click('#btn-play'); await pg.wait_for_timeout(600)
                await pg.evaluate("(w) => { const s = __tt.settings(); s.mode = 'race'; s.laps = 5; s.skill = 'hard'; s.world = w; s.slots = [0, 1, 2, 3].map(() => ({ type: 'cpu' })); }", w)
                await pg.evaluate(WATCH); await pg.click('#btn-start'); await pg.wait_for_function("__tt.game.state === 'race'"); await pg.wait_for_timeout(SEC * 1000)
                n = await pg.evaluate(SNAP); await pg.click('#btn-ab'); await pg.wait_for_timeout(SEC * 600); o = await pg.evaluate(SNAP)
            except Exception as e: n = o = {}; bad.append('FAILED ' + str(e)[:200])
            out[w] = dict(new=n, old=o, bad=bad); fails += bool(bad)
            f = lambda r: f"{r.get('music')} {r.get('amb')} eng {r.get('eng')} {r.get('engDur')}s skid {r.get('skid')} hits {json.dumps(r.get('rec'))} synth {r.get('synth')} peak {r.get('peak')} rms {r.get('rms')}"
            print(f'{w}\n   new {f(n)}\n   old {f(o)}' + (f'\n   PROBLEM {bad}' if bad else ''), flush=True); await pg.close()
        json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'sound_tour.json'), 'w'), indent=1); print('tables', len(ids), 'with problems', fails); await b.close()
asyncio.run(main())
