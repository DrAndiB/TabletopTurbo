// Rivals balance (1.9): full races with a computer driver in the human seat (a stand-in for the player), against
// three CPU drivers. Query: ids=<world,...> (default: every table), skill=auto|easy|normal|hard (the rivals),
// pro=1 (Pro rivals, as in a Pro championship), bot=hard|pro|normal (the stand-in), races=<n per table>, laps=<n>,
// fresh=1 (forget the Matched levels first), delay=<s> (the stand-in starts s seconds late). Prints per race: the stand-in's place, the gap to the car behind
// (+, won) or to the winner (-, lost), the Matched level before and after, stuck resets and respawns.
(async () => {
  const q = new URLSearchParams(location.search);
  const g = __tt.game, s = __tt.settings();
  const ids = (q.get('ids') || '').split(',').filter(Boolean);
  const pro = q.get('pro') === '1', bot = q.get('bot') || 'hard', races = +(q.get('races') || 1), laps = +(q.get('laps') || 3);
  if (q.get('fresh') === '1') localStorage.removeItem('tabletop-turbo.pace.v2');
  const out = [];
  const list = ids.length ? ids : (await import('/js/worlds/index.js')).WORLDS.map((w) => w.id);
  for (const id of list) {
    for (let r = 0; r < races; r++) {
      s.world = id; s.mode = 'race'; s.laps = laps; s.skill = q.get('skill') || 'auto';
      s.slots = [{ type: 'keys' }, { type: 'cpu' }, { type: 'cpu' }, { type: 'cpu' }];
      await __tt.start();
      if (pro) g.startMatch({ drivers: g.cars.map((e) => e.driver), mode: 'race', laps, skill: s.skill, catchup: s.catchup, pro: true });
      const AI = g.cars.find((e) => e.ai).ai.constructor;
      const me = g.cars.find((e) => e.human);
      me.ai = new AI(me.car, g.track, g.physics, bot, 50 + r);
      // delay=<s>: the stand-in stays on the grid for s seconds after GO (a bad start: can it win the race back?)
      const delay = +(q.get('delay') || 0);
      if (delay > 0) {
        const drive = me.ai.update.bind(me.ai);
        me.ai.update = (dt, cars, opts) => { if (g.state === 'race' && g.raceTime < delay) { const c = me.car; c.throttle = 0; c.brake = 1; c.steer = 0; return; } drive(dt, cars, opts); };
      }
      if (q.get('nodrift') === '1') for (const e of g.cars) e.car.spec.drift = false;
      const lvl0 = g.paceLevel;
      let resp = 0, respMe = 0;
      const orig = g.respawn.bind(g); g.respawn = (e) => { resp++; if (e === me) respMe++; return orig(e); };
      for (let i = 0; i < 900 && g.state !== 'matchEnd'; i++) g.simulate(0.5);
      g.respawn = orig;
      const st = [...g.finishOrder];
      const i = st.indexOf(me);
      const gap = i < 0 ? null : i === 0 ? (st[1] && st[1].finished ? st[1].finishTime - me.finishTime : 9) : -(me.finishTime - st[0].finishTime);
      out.push(`${id.padEnd(12)} ${pro ? 'PRO ' : ''}place=${i + 1} gap=${gap == null ? '?' : gap.toFixed(2).padStart(6)} lvl=${lvl0.toFixed(1)}->${g.paceLevel.toFixed(1)} win=${st[0] ? st[0].finishTime.toFixed(1) : '?'} stuck=${g.stuckResets} resp=${resp} (me ${respMe}) state=${g.state}`);
    }
  }
  return out.join('\n');
})()
