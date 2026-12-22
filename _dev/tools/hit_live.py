"""Recorded hits in real races: which materials sound, how often, and what happens with the A/B button and missing files.
usage: python hit_live.py [world] [seconds]"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
BASE = os.environ.get('TT_BASE', 'http://localhost:8123/'); WORLD = sys.argv[1] if len(sys.argv) > 1 else 'breakfast'; SECS = int(sys.argv[2]) if len(sys.argv) > 2 else 40
ARGS = ['--autoplay-policy=no-user-gesture-required', '--ignore-gpu-blocklist'] + (['--use-angle=d3d11'] if os.name == 'nt' else [])
WATCH = """() => { const S = __tt.sound; window.__h = { rec: {}, synth: 0, max: 0, peak: 0, same: 0 }; const st = S.strike.bind(S), nb = S.noiseBurst.bind(S); let last = {};
  S.strike = (k, ...a) => { const n = S.strikes.length, r = st(k, ...a); const id = k + (S.lastTake[k + 'hard'] ?? '') + '/' + (S.lastTake[k + 'soft'] ?? ''); if (r) { __h.rec[k] = (__h.rec[k] || 0) + 1; } __h.max = Math.max(__h.max, S.strikes.length); return r; };
  S.noiseBurst = (...a) => { __h.synth++; return nb(...a); };
  const an = S.ctx.createAnalyser(); an.fftSize = 32768; S.master.connect(an); const d = new Float32Array(32768); setInterval(() => { an.getFloatTimeDomainData(d); for (const x of d) if (Math.abs(x) > __h.peak) __h.peak = Math.abs(x); }, 400); }"""
async def race(ctx, bad, block=False, old=False):
    pg = await ctx.new_page(); pg.set_default_timeout(120000); pg.on('pageerror', lambda e: bad.append(str(e)))
    if block: await pg.route('**/audio/fx/*', lambda r: r.fulfill(status=404))
    await pg.goto(f'{BASE}?quality=low&world={WORLD}&ab=1'); await pg.wait_for_selector('#screen-title.active'); await pg.click('#btn-play'); await pg.wait_for_timeout(1000)
    await pg.evaluate(f"() => {{ const s = __tt.settings(); s.mode = 'race'; s.laps = 5; s.skill = 'hard'; s.world = '{WORLD}'; s.slots = [0, 1, 2, 3].map(() => ({{ type: 'cpu' }})); }}")
    await pg.evaluate(WATCH); await pg.click('#btn-start'); await pg.wait_for_function("__tt.game.state === 'race'")
    if old: await pg.click('#btn-ab')
    await pg.wait_for_timeout(SECS * 1000)
    r = await pg.evaluate("() => ({ ...__h, peak: +(20 * Math.log10(__h.peak)).toFixed(1), btn: document.querySelector('#btn-ab').textContent, skid: !!__tt.sound.engines[0].skr })")
    # the same collision by hand, before and after a tap
    flip = await pg.evaluate("""() => { const S = __tt.sound, one = () => { const a = { ...__h.rec }, s = __h.synth; S.bump(20, 0, null, 'glass'); return (__h.rec.glass || 0) > (a.glass || 0) ? 'recorded' : __h.synth > s ? 'synthesised' : 'nothing'; };
        const a = one(); document.querySelector('#btn-ab').click(); const b = one(); return [a, b, 'untagged: ' + (() => { const s = __h.synth; S.bump(20, 0, null, null); return __h.synth > s ? 'synthesised' : '?'; })()]; }""")
    await pg.close(); return r, flip
async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch(args=ARGS)
        except Exception: b = await p.chromium.launch(channel='msedge', args=ARGS)
        ctx = await b.new_context(viewport={'width': 1000, 'height': 560}); bad = []
        for name, k in (('new', {}), ('old', {'old': True}), ('files missing', {'block': True})): r, f = await race(ctx, bad, **k); print(name, json.dumps(r), '\n    one glass hit, then a tap on the button and another:', f)
        print('page errors:', bad); await b.close()
asyncio.run(main())
