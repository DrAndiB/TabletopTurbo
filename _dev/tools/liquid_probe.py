"""How do the cars go through the liquids of a table? Speed going in and out, time inside, slip, how many at once, and how often.
usage: python liquid_probe.py [world,world | all] [seconds of race]      (game served at TT_BASE; four computer drivers)
The race runs faster than real time (?test=1), without pictures or sound. Writes out/liquid_probe.json as well."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.environ.get('TT_BASE', 'http://localhost:8123/')
WORLDS = sys.argv[1] if len(sys.argv) > 1 else 'all'; SECS = int(sys.argv[2]) if len(sys.argv) > 2 else 150
ARGS = ['--autoplay-policy=no-user-gesture-required', '--ignore-gpu-blocklist'] + (['--use-angle=d3d11'] if os.name == 'nt' else [])
RACE = """async ([w, secs]) => { const s = __tt.settings(); s.mode = 'race'; s.laps = 99; s.skill = 'hard'; s.world = w; s.slots = [0, 1, 2, 3].map(() => ({ type: 'cpu' })); await __tt.start();
  const G = __tt.game, P = G.physics, runs = [], cur = new Map(), lap = G.track.length, most = {}; let t = 0;
  while (G.state !== 'race') G.simulate(1 / 60);
  for (; t < secs; t += 1 / 60) { G.simulate(1 / 60); const n = {};
    for (const e of G.cars) { const c = e.car, k = c.state === 'drive' && !c.airborne ? P.liquidAt(c.x, c.z) : null, r = cur.get(e); if (k) n[k] = (n[k] || 0) + 1;
      if (r && r.k !== k) { runs.push([r.k, r.v0, +c.speed.toFixed(1), +(t - r.t).toFixed(3), +r.slow.toFixed(1), +r.slip.toFixed(1)]); cur.delete(e); }
      if (k && !cur.has(e)) cur.set(e, { k, t, v0: +c.speed.toFixed(1), slow: 99, slip: 0 });
      const q = cur.get(e); if (q) { q.slow = Math.min(q.slow, c.speed); q.slip = Math.max(q.slip, c.slip); } }
    for (const k in n) most[k] = Math.max(most[k] || 0, n[k]); }
  return { runs, most, vehicle: G.def.vehicle || 'sports', max: G.cars[0].car.spec.maxSpeed, laps: G.cars.map((e) => +(e.progress / lap).toFixed(1)), kinds: P.surfaces.filter((q) => q.liquid).map((q) => [q.liquid, q.kind, +(q.bb[2] - q.bb[0]).toFixed(0), +(q.bb[3] - q.bb[1]).toFixed(0)]) }; }"""
async def main():
    out = {}
    async with async_playwright() as p:
        try: b = await p.chromium.launch(args=ARGS)
        except Exception: b = await p.chromium.launch(channel='msedge', args=ARGS)
        ctx = await b.new_context(viewport={'width': 640, 'height': 360}); pg = await ctx.new_page(); await pg.goto(BASE + '?quality=low&test=1'); await pg.wait_for_function('window.__tt && __tt.ready', timeout=120000)
        ids = WORLDS.split(',') if WORLDS != 'all' else await pg.evaluate("import('./js/worlds/index.js').then((m) => m.WORLDS.map((w) => w.id))"); await pg.close()
        for w in ids:
            pg = await ctx.new_page(); pg.set_default_timeout(180000)
            await pg.goto(f'{BASE}?quality=low&test=1&world={w}'); await pg.wait_for_function('window.__tt && __tt.ready')
            r = await pg.evaluate(RACE, [w, SECS]); await pg.close(); out[w] = r
            if not r['kinds']: continue
            print(f'{w} ({r["vehicle"]}, top speed {r["max"]}, laps {r["laps"]}): ' + ', '.join(f'{k} {s} {x}x{z}' for k, s, x, z in r['kinds']))
            for k in dict.fromkeys(q[0] for q in r['kinds']):
                q = [x for x in r['runs'] if x[0] == k]; md = lambda i: sorted(x[i] for x in q)[len(q) // 2]
                print(f'   {k:9s} ' + (f'{len(q):3d} times, in {md(1)}, out {md(2)}, inside {md(3):.2f} s (up to {max(x[3] for x in q):.2f}), most slip {md(5)}, at once {r["most"][k]}' if q else 'never driven through'), flush=True)
        json.dump(out, open(os.path.join(HERE, 'out', 'liquid_probe.json'), 'w')); await b.close()
asyncio.run(main())
