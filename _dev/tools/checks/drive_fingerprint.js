(async () => {
  // A seeded race (sound calls stubbed, they draw random numbers too): the same code must give the same numbers,
  // so a change that should not touch the driving can be proved not to. Also lists the events that make sounds.
  let a = 12345; Math.random = () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const S = __tt.sound; for (const k of ['bump', 'crunch', 'land', 'clack', 'jump', 'fall', 'plop', 'whoosh', 'turbo', 'bog', 'cue', 'beep']) S[k] = () => {};
  const s = __tt.settings(); s.mode = 'race'; s.laps = 8; s.skill = 'normal'; s.slots = [0, 1, 2, 3].map(() => ({ type: 'cpu' }));
  await __tt.start();
  const g = __tt.game, ev = {}; a = 777; performance.now = () => g.time * 1000; // (the computer drivers' wobble follows the clock)
  for (const [i, e] of g.cars.entries()) if (e.ai) e.ai.phase = i;
  const h = g.handleEvent.bind(g);
  g.handleEvent = (e) => { const k = e.type + (e.other ? ':car' : e.obj ? ':obj' : '') + (e.mat ? ':' + e.mat : ''); (ev[k] = ev[k] || []).push(Math.round(e.strength || 0)); return h(e); };
  for (let i = 0; i < 180; i++) g.simulate(1);
  let hash = 0; for (const e of g.cars) for (const v of [e.car.x, e.car.z, e.car.vx, e.car.vz, e.car.angle, e.progress]) { const q = Math.round(v * 1e6) | 0; hash = (Math.imul(hash, 31) + q) | 0; }
  const out = {}; for (const [k, v] of Object.entries(ev)) { v.sort((x, y) => x - y); const q = (p) => v[Math.floor((v.length - 1) * p)]; out[k] = { n: v.length, p10: q(0.1), p50: q(0.5), p90: q(0.9), max: q(1) }; }
  return { hash, progress: g.cars.map((e) => +e.progress.toFixed(3)), events: out };
})()
