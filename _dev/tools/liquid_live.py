"""Driving through liquids in real races: does every crossing sound, does the rolling sound always end, do the switches work?
usage: python liquid_live.py [world,world] [seconds]      (game served at TT_BASE; the first car counts as a player)
Liquids that no car went through on its own are steered through afterwards."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
BASE = os.environ.get('TT_BASE', 'http://localhost:8123/'); WORLDS = (sys.argv[1] if len(sys.argv) > 1 else 'breakfast,rooftop').split(','); SECS = int(sys.argv[2]) if len(sys.argv) > 2 else 50
ARGS = ['--autoplay-policy=no-user-gesture-required', '--ignore-gpu-blocklist'] + (['--use-angle=d3d11'] if os.name == 'nt' else [])
WATCH = """() => { const S = __tt.sound, G = __tt.game; G.cars[0].human = true; G.cars[0].driver = { ...G.cars[0].driver };
  window.__h = { calls: {}, takes: {}, twice: 0, most: 0, loops: 0, late: 0, slip: {}, wrong: 0, synth: 0 }; let last = {};
  const lq = S.liquid.bind(S), pt = S.playTake.bind(S), nb = S.noiseBurst.bind(S);
  S.liquid = (n, p, v, pan, hu) => { const k = n + ' ' + p + (hu ? ' player' : ' rival'); __h.calls[k] = (__h.calls[k] || 0) + 1; return lq(n, p, v, pan, hu); };
  S.playTake = (src, takes, id, ...r) => { const was = S.lastTake[id], x = pt(src, takes, id, ...r); if (src.includes('liquid')) { __h.takes[id] = (__h.takes[id] || 0) + 1; if (was === S.lastTake[id]) __h.twice++; } return x; };
  S.noiseBurst = (...a) => { __h.synth++; return nb(...a); };
  const tick = () => { requestAnimationFrame(tick); let n = 0; S.engines.forEach((e, i) => { const c = G.cars[i] && G.cars[i].car; if (e.wade && e.wade.s) n++; if (e.wade && c && !c.liquid) __h.late++;
      if (c && c.liquid) { const q = (__h.slip[c.liquid] = __h.slip[c.liquid] || [0, 0, 0]); q[0]++; q[1] += c.slip > 7; q[2] = Math.max(q[2], +c.slip.toFixed(1)); } });
    __h.loops = Math.max(__h.loops, n); __h.most = Math.max(__h.most, S.wades.length); }; tick(); }"""
# by hand, in a quiet moment: put the first car into a liquid and look at what sounds
HAND = """async (name) => { const S = __tt.sound, G = __tt.game, wait = (ms) => new Promise((r) => setTimeout(r, ms)), out = {};
  const on = () => S.engines.some((e) => e.wade), roll = async (ms, f) => { const t = performance.now(); while (performance.now() - t < ms) { S.updateLiquid(0, name, 40, 0, 1, true); if (f) f(); await wait(16); } };
  const freeze = G.updateAudio; G.updateAudio = () => {};
  try {
    const n = () => Object.values(__h.takes).reduce((a, b) => a + b, 0); let a;
    a = n(); S.liquid(name, 'in', 40, 0, true); await roll(300); out.normal = [n() - a, on()];
    S.updateLiquid(0, null, 40, 0, 1, true); out['car gone'] = on();
    S.setEffects(false); a = n(); S.liquid(name, 'in', 40, 0, true); await roll(200); out['effects off'] = [n() - a, on()]; S.setEffects(true);
    S.createEngines(G.cars.length, S.vtype); // (switching effects off ends the engines until the next race)
    await roll(200); S.setPaused(true); a = n(); out['paused'] = [on()]; await roll(200); S.liquid(name, 'in', 40); out['paused'].push(n() - a, on()); S.setPaused(false);
    a = n(); S.liquid('lava', 'in', 40, 0, true); S.liquid('toString', 'in', 40, 0, true); S.liquid(undefined, 'out', 40); S.updateLiquid(0, 'lava', 40, 0, 1, true); out['unknown name'] = [n() - a, on()];
    S.ab = true; S.setOld(true); a = n(); S.liquid(name, 'in', 40, 0, true); await roll(200); out['old sound'] = [n() - a, on()]; S.setOld(false); S.ab = false;
  } finally { G.updateAudio = freeze; }
  return out; }"""
async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch(args=ARGS)
        except Exception: b = await p.chromium.launch(channel='msedge', args=ARGS)
        ctx = await b.new_context(viewport={'width': 900, 'height': 460})
        async def race(w, block=False):
            pg = await ctx.new_page(); pg.set_default_timeout(120000); bad = []; pg.on('pageerror', lambda e: bad.append(str(e)[:200])); pg.on('console', lambda m: bad.append(m.text[:140]) if m.type == 'error' and not block else None)
            got = []; pg.on('response', lambda r: got.append(r.url.split('/')[-1]) if 'liquid-' in r.url else None)
            if block: await pg.route('**/audio/fx/liquid*', lambda r: r.fulfill(status=404))
            await pg.goto(f'{BASE}?quality=low&world={w}'); await pg.wait_for_selector('#screen-title.active'); await pg.click('#btn-play'); await pg.wait_for_timeout(600)
            await pg.evaluate("(w) => { const s = __tt.settings(); s.mode = 'race'; s.laps = 9; s.skill = 'hard'; s.world = w; s.slots = [0, 1, 2, 3].map(() => ({ type: 'cpu' })); }", w)
            await pg.click('#btn-start'); await pg.wait_for_function("__tt.game.state === 'race'"); await pg.evaluate(WATCH); return pg, bad, got
        # whichever car comes up to a puddle is moved sideways into line with it, at the speed it has
        DRIVE = """async ([sec, done]) => { const names = new Set(done); const G = __tt.game, T = G.track, seen = [], end = performance.now() + sec * 1000, busy = new Set();
          const spots = G.physics.surfaces.filter((s) => s.liquid && !names.has(s.liquid)).map((q) => { const name = q.liquid, mx = (q.bb[0] + q.bb[2]) / 2, mz = (q.bb[1] + q.bb[3]) / 2; let k = 0, best = 1e9; for (let j = 0; j < T.x.length; j++) { const d = Math.hypot(T.x[j] - mx, T.z[j] - mz); if (d < best) { best = d; k = j; } }
            const j = (k + 2) % T.x.length, l = Math.hypot(T.x[j] - T.x[k], T.z[j] - T.z[k]); return { name, mx, mz, ux: (T.x[j] - T.x[k]) / l, uz: (T.z[j] - T.z[k]) / l }; });
          while (performance.now() < end) { await new Promise((r) => requestAnimationFrame(r));
            G.cars.forEach((e, i) => { const c = e.car; if (busy.has(i)) return; for (const p of spots) { const dx = p.mx - c.x, dz = p.mz - c.z, a = dx * p.ux + dz * p.uz, b = -dx * p.uz + dz * p.ux; if (a < 6 || a > 12 || Math.abs(b) > 30) continue;
              c.x -= b * p.uz; c.z += b * p.ux; const v = c.speed; c.angle = Math.atan2(p.uz, p.ux); c.vx = p.ux * v; c.vz = p.uz * v; busy.add(i);
              const r = { liquid: p.name, car: e.human ? 'player' : 'rival', speed: 0, frames: 0, spray: 0 }, t = performance.now();
              const f = () => { const w = G.sound.engines[i]?.wade; if (c.liquid) { r.frames++; r.speed ||= +c.speed.toFixed(1); } if (w && w.s) r.spray++; if (performance.now() - t < 700) requestAnimationFrame(f); else { r.ended = !w || !!c.liquid; seen.push(r); busy.delete(i); } }; f(); break; } }); }
          return seen; }"""
        for w in WORLDS:
            pg, bad, got = await race(w); await pg.wait_for_timeout(SECS * 1000); r = await pg.evaluate('__h'); print(f'\n{w}: files {sorted(set(got))}\n  crossings {json.dumps(r["calls"])}\n  takes {json.dumps(r["takes"])}, same take twice {r["twice"]}, at most {r["most"]} takes and {r["loops"]} sprays at once, frames sounding outside a liquid {r["late"]}\n  slip in the liquid [frames, above 7, most] {json.dumps(r["slip"])}')
            names = await pg.evaluate("[...new Set(__tt.game.physics.surfaces.map((q) => q.liquid).filter(Boolean))]"); done = [n for n in names if n + ' in player' in r['calls'] and n + ' out player' in r['calls']]
            if len(done) < len(names):
                seen = await pg.evaluate(DRIVE, [40, done]); print(f"  steered through {sorted(set(names) - set(done))}: {len(seen)} times, {sum(x['frames'] > 0 for x in seen)} in the liquid, all ended {all(x['ended'] for x in seen)}, e.g. {json.dumps(seen[:3])}")
                r = await pg.evaluate('__h'); print('  crossings now', json.dumps(r['calls']), 'takes', json.dumps(r['takes']), 'at most', r['most'], 'sprays', r['loops'], 'outside', r['late'])
            for n in names: print(f'  {n} by hand:', json.dumps(await pg.evaluate(HAND, n)))
            print('  errors', bad); await pg.close()
        pg, bad, _ = await race(WORLDS[0], True); await pg.wait_for_timeout(15000); r = await pg.evaluate('__h'); print(f'\n{WORLDS[0]} without the recordings: crossings {sum(r["calls"].values())}, takes {json.dumps(r["takes"])}, noise bursts {r["synth"]}, errors {bad}'); await pg.close()
        await b.close()
asyncio.run(main())
