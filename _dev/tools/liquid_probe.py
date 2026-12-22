"""How do the cars go through the liquids of a table? Speed going in and out, time inside, how many at once, and how often.
usage: python liquid_probe.py [world,world] [seconds]      (game served at TT_BASE; four computer drivers)"""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
BASE = os.environ.get('TT_BASE', 'http://localhost:8123/'); WORLDS = (sys.argv[1] if len(sys.argv) > 1 else 'breakfast,rooftop').split(','); SECS = int(sys.argv[2]) if len(sys.argv) > 2 else 60
ARGS = ['--autoplay-policy=no-user-gesture-required', '--ignore-gpu-blocklist'] + (['--use-angle=d3d11'] if os.name == 'nt' else [])
WATCH = """() => { const G = __tt.game; window.__p = { runs: [], calls: [], most: 0, frames: 0, both: {} }; const cur = new Map(), S = __tt.sound, was = S.liquid ? S.liquid.bind(S) : null;
  S.liquid = (...a) => { __p.calls.push([a[0], a[1], +a[2].toFixed(1), +a[3].toFixed(2), a[4]]); if (was) return was(...a); };
  const tick = () => { requestAnimationFrame(tick); if (G !== __tt.game || G.state !== 'race') return; __p.frames++; let n = 0;
    for (const e of G.cars) { const c = e.car, k = c.liquid || null, r = cur.get(e); if (k) n++;
      if (r && r.k !== k) { __p.runs.push([r.k, r.v0, +c.speed.toFixed(1), +(G.time - r.t).toFixed(2), +r.slow.toFixed(1), r.seen]); cur.delete(e); }
      if (k && !cur.has(e)) cur.set(e, { k, t: G.time, v0: +c.speed.toFixed(1), slow: c.speed, seen: G.onScreen(c.x, c.y, c.z, 0.2) });
      const q = cur.get(e); if (q) q.slow = Math.min(q.slow, c.speed); }
    __p.most = Math.max(__p.most, n); __p.both[n] = (__p.both[n] || 0) + 1; }; tick(); }"""
async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch(args=ARGS)
        except Exception: b = await p.chromium.launch(channel='msedge', args=ARGS)
        ctx = await b.new_context(viewport={'width': 900, 'height': 460})
        for w in WORLDS:
            pg = await ctx.new_page(); pg.set_default_timeout(120000); bad = []; pg.on('pageerror', lambda e: bad.append(str(e)[:200]))
            await pg.goto(f'{BASE}?quality=low&world={w}'); await pg.wait_for_selector('#screen-title.active'); await pg.click('#btn-play'); await pg.wait_for_timeout(600)
            await pg.evaluate("(w) => { const s = __tt.settings(); s.mode = 'race'; s.laps = 9; s.skill = 'hard'; s.world = w; s.slots = [0, 1, 2, 3].map(() => ({ type: 'cpu' })); }", w)
            await pg.click('#btn-start'); await pg.wait_for_function("__tt.game.state === 'race'"); await pg.evaluate(WATCH); await pg.wait_for_timeout(SECS * 1000)
            r = await pg.evaluate('__p'); kinds = await pg.evaluate("__tt.game.physics.surfaces.filter((s) => s.liquid).map((s) => [s.liquid, s.kind, s.bb.map((v) => +v.toFixed(1))])")
            print(f'\n{w}: {r["frames"]} frames, liquids {json.dumps(kinds)}\n  most cars in a liquid at once {r["most"]}, frames by number of cars {r["both"]}, calls {len(r["calls"])}')
            for k in sorted({x[0] for x in r['runs']}):
                q = [x for x in r['runs'] if x[0] == k]; md = lambda i: sorted(x[i] for x in q)[len(q) // 2]
                print(f'  {k}: {len(q)} times, speed in {min(x[1] for x in q)}..{max(x[1] for x in q)} (middle {md(1)}), slowest {md(4)}, out {md(2)}, inside {min(x[3] for x in q)}..{max(x[3] for x in q)} s (middle {md(3)})')
            print('  first calls', r['calls'][:6], 'errors', bad); await pg.close()
        await b.close()
asyncio.run(main())
