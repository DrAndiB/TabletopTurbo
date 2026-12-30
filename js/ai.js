// CPU drivers: follow a racing line, slow for corners, steer round obstacles and recover when stuck.
import { clamp, wrapAngle, rng } from './util.js';
import { DRIFT } from './physics.js';

export const SKILLS = {
  // drift: chance of sliding through a corner where a drift car can (Drift Cup, Pro)
  // craft: how much they race a human driver (see CRAFT): defend, tuck into a slipstream, lean on a car alongside
  easy: { speed: 0.8, corner: 0.8, wobble: 0.35, mistakes: 0.06, drift: 0.35, craft: 0 },
  normal: { speed: 0.9, corner: 0.9, wobble: 0.15, mistakes: 0.03, drift: 0.75, craft: 0.4 },
  hard: { speed: 0.985, corner: 1.0, wobble: 0.04, mistakes: 0.008, drift: 0.95, craft: 0.8 },
  pro: { speed: 1.0, corner: 1.02, wobble: 0.02, mistakes: 0.004, drift: 1.0, craft: 1 },
};

// Racecraft against human drivers. Defend: a human up to `behind` units behind and within `width` sideways makes the
// driver move across to cover that side (up to `cover` units, scaled by craft), re-deciding every `react` s (divided
// by craft), so a quick switch still gets past. Tuck in: a car `tuck` units ahead on a straight pulls the driver
// into its slipstream (the existing overtaking then takes it past). Lean: a human right alongside gets a nudge of
// `lean` steering towards it (Pro drivers only: craft 1).
const CRAFT = { behind: 15, width: 7, cover: 3.4, react: 0.75, tuck: [9, 24], tuckW: 4.5, lean: 0.11 };

export class AIDriver {
  constructor(car, track, physics, skillName = 'normal', seed = 1) {
    this.car = car; this.track = track; this.physics = physics;
    this.skill = SKILLS[skillName] || SKILLS.normal;
    this.r = rng(seed * 977 + 13);
    this.phase = this.r() * 100;
    this.personal = (this.r() - 0.5) * 0.6; // preferred side
    this.stuckT = 0; this.reverseT = 0; this.reverseSteer = 0;
    this.mistakeT = 0; this.mistakeSteer = 0;
    this.avoid = 0;
    this.defT = 0; this.defend = 0;
  }

  lineOffset(s) {
    const tr = this.track;
    // average curvature ahead -> move to the inside of the coming corner
    let k = 0;
    for (let d = 0; d <= 16; d += 4) k += tr.curv[tr.idx(s + d)];
    k /= 5;
    const half = tr.w[tr.idx(s)] / 2 - this.car.spec.r - 1.0;
    const wave = Math.sin(s / 37 + this.phase) * 0.25 + this.personal;
    return clamp(k * 70 + wave * half, -half, half);
  }

  // lv: the floor to look on, where a table has two (Track.lv: 0, 1, or 2 where the road changes floors)
  blocked(x, z, rad, lv) {
    const P = this.physics, cols = P.colliders, n = cols.length, floors = P.levels, over = this.car.airborne && this.car.spec.glide ? this.car.y - 2 : 0;
    if (!P.cH || P.cH.length !== n) P.refreshColliderCache();
    const BB = P.cBB, H = P.cH; // boxes and heights as flat arrays (physics.js refreshColliderCache)
    for (let i = 0; i < n; i++) {
      if (H[i] < 1.2 || H[i] < over) continue;
      const o = i * 4;
      if (x + rad < BB[o] || x - rad > BB[o + 2] || z + rad < BB[o + 1] || z - rad > BB[o + 3]) continue;
      if (floors && cols[i].level != null && lv !== 2 && cols[i].level !== lv) continue;
      if (P.circleVsCollider(x, z, rad, cols[i])) return true;
    }
    if (floors && lv === 1) { const f = floors[1].solid, q = rad + 0.4; if (!f(x, z) || !f(x + q, z) || !f(x - q, z) || !f(x, z + q) || !f(x, z - q)) return true; } // a gap in the upper floor
    for (const d of P.dynamics) {
      if (d.state === 'live' && (x - d.x) ** 2 + (z - d.z) ** 2 < (rad + d.r) ** 2) return true;
    }
    for (const h of P.holes) if (h.open !== false && (h.level == null || h.level === lv) && (h.hw != null ? P.inHole({ ...h, hw: h.hw + rad, hd: h.hd + rad }, x, z) : (x - h.x) ** 2 + (z - h.z) ** 2 < (rad + h.r) ** 2)) return true;
    return false;
  }

  hazard(x, z, lv) {
    const k = this.physics.surfaceAt(x, z, 0, 99, lv === 1 ? 1 : 0);
    return k === 'slick' || k === 'sticky' || k === 'water';
  }

  // Ground that is quicker in places (Long Grass: mown strips). pace(x, z) -> share of top speed: the lane with the most
  // of it over the next stretch, unless it lies too far from the racing line. Decided a few times a second.
  quickLane(s, look, off, dt, pace) {
    const tr = this.track;
    this.laneT = (this.laneT ?? 0) - dt;
    if (this.laneT <= 0) {
      this.laneT = 0.22;
      const half = tr.w[tr.idx(s + look)] / 2 - this.car.spec.r - 0.6;
      let best = -Infinity, pick = 0;
      for (let l = -half; l <= half + 1e-6; l += half / 4) {
        let q = 0;
        for (const d of [look * 0.7, look, look * 1.5, look * 2.1]) { const p = tr.place(s + d, l); q += pace(p.x, p.z); }
        q -= Math.abs(l - off) * 0.035 + Math.abs(l - (this.lane ?? off)) * 0.012;
        if (q > best) { best = q; pick = l; }
      }
      this.lane = pick;
    }
    return this.lane;
  }

  update(dt, cars, opts = {}) {
    const car = this.car, tr = this.track, sk = this.skill;
    if (car.state !== 'drive') { car.throttle = car.brake = car.steer = 0; return; }
    const speed = Math.max(0, car.fwdSpeed);
    const s = car.trackS ?? 0;

    // recovering from being stuck
    if (this.reverseT > 0) {
      this.reverseT -= dt;
      car.throttle = 0; car.brake = 1; car.steer = this.reverseSteer;
      return;
    }

    const look = 6 + speed * 0.28;
    let off = this.lineOffset(s + look);
    if (opts.paceLine) off = this.quickLane(s, look, off, dt, opts.paceLine);
    // obstacle / hazard probing along the line ahead
    const half = tr.w[tr.idx(s + look)] / 2 - car.spec.r - 0.6;
    let shift = 0;
    for (let d = 5; d <= 22; d += 4.5) {
      const base = this.lineOffset(s + d) + this.avoid;
      const p = tr.place(s + d, base), lv = tr.lv ? tr.lv[tr.idx(s + d)] : undefined;
      if (this.blocked(p.x, p.z, car.spec.r + 0.8, lv) || this.hazard(p.x, p.z, lv)) {
        // pick the clearer side
        let best = null;
        for (const o of [3.5, -3.5, 6.5, -6.5, 9.5, -9.5]) {
          const q = tr.place(s + d, clamp(base + o, -half - 2, half + 2));
          if (!this.blocked(q.x, q.z, car.spec.r + 1.0, lv) && !this.hazard(q.x, q.z, lv)) { best = o; break; }
        }
        if (best !== null) { shift = best; break; }
      }
    }
    // overtaking: car right ahead, slower
    for (const o of cars) {
      if (o === car || o.state !== 'drive' || ((this.physics.levels || o.spec.glide || car.spec.glide) && Math.abs(o.y - car.y) > 3)) continue; // (on another floor, in the air)
      const dx = o.x - car.x, dz = o.z - car.z;
      const ahead = dx * Math.cos(car.angle) + dz * Math.sin(car.angle);
      const side = -dx * Math.sin(car.angle) + dz * Math.cos(car.angle);
      if (ahead > 0 && ahead < 9 && Math.abs(side) < 2.6 && o.fwdSpeed < speed - 2) {
        shift += side > 0 ? -2.6 : 2.6;
      }
    }
    // racecraft (see CRAFT): defend against a human close behind, tuck into a slipstream, lean on a human alongside
    let lean = 0;
    if (sk.craft > 0 && opts.lat == null) {
      const ca = Math.cos(car.angle), sa = Math.sin(car.angle);
      let chaser = null, straight = true;
      for (let d = 0; d <= 30; d += 6) if (Math.abs(tr.curv[tr.idx(s + d)]) > 0.012) { straight = false; break; }
      for (const o of cars) {
        if (o === car || o.state !== 'drive') continue;
        const dx = o.x - car.x, dz = o.z - car.z;
        const ahead = dx * ca + dz * sa, side = -dx * sa + dz * ca;
        const human = o.ent && o.ent.human;
        if (human && ahead < -2 && ahead > -CRAFT.behind && Math.abs(side) < CRAFT.width) { if (!chaser || ahead > chaser.ahead) chaser = { ahead, side }; }
        else if (human && sk.craft >= 1 && Math.abs(ahead) < 2.6 && Math.abs(side) < 4.2 && speed > 15) lean = Math.sign(side);
        else if (straight && shift === 0 && ahead > CRAFT.tuck[0] && ahead < CRAFT.tuck[1] && Math.abs(side) < CRAFT.tuckW) shift += side * 0.6 * sk.craft;
      }
      this.defT -= dt;
      if (this.defT <= 0) { this.defT = CRAFT.react / sk.craft; this.defend = chaser ? clamp(chaser.side, -CRAFT.cover, CRAFT.cover) * sk.craft : 0; }
      if (!chaser) this.defend *= Math.exp(-2 * dt);
      if (this.defend && shift === 0) shift = this.defend;
    }
    this.avoid += (shift - this.avoid) * (1 - Math.exp(-(shift !== 0 ? 6 : 1.5) * dt));
    off = clamp(off + this.avoid, -half - 1.5, half + 1.5);
    if (opts.lat != null) off = opts.lat; // the game steers it past a timed hazard (Game.aiDodge)

    const tgt = opts.aim || tr.place(s + look, off); // (aim: a way off the road the table knows, def.aiAim)
    const want = Math.atan2(tgt.z - car.z, tgt.x - car.x);
    let diff = wrapAngle(want - car.angle);
    let steer = clamp(diff * 2.6 - car.w * 0.12, -1, 1);

    // knocked loose by a crash: no mistakes, steer towards the line (which counters the slide),
    // keep a bit of throttle so the car doesn't stall, and don't count it as stuck
    if (car.stun > 0.06) {
      this.mistakeT = 0; this.stuckT = 0;
      car.steer = clamp(diff * 2.2, -1, 1);
      car.throttle = Math.abs(diff) > 1.3 ? 0.35 : 0.75;
      car.brake = 0;
      return;
    }

    if (car.spec.drift && this.driftDrive(dt, speed, s, tgt, opts)) return;

    // occasional small mistakes
    this.mistakeT -= dt;
    if (this.mistakeT <= 0 && this.r() < sk.mistakes * dt * 10) { this.mistakeT = 0.25 + this.r() * 0.35; this.mistakeSteer = this.r() < 0.5 ? -1 : 1; }
    if (this.mistakeT > 0) steer = clamp(steer + this.mistakeSteer * 0.7, -1, 1);
    steer += Math.sin(performance.now() / 300 + this.phase) * sk.wobble * 0.15;
    if (lean) steer += lean * CRAFT.lean;

    // target speed from the tightest curve ahead
    let kmax = 0;
    const span = 8 + speed * 0.9;
    for (let d = 0; d <= span; d += 2) kmax = Math.max(kmax, Math.abs(tr.curv[tr.idx(s + d)]));
    const sp = car.spec;
    // speedMul: straight-line pace (catch-up, slipstream, turbo); paceMul < 1 also eases off in corners
    const pace = Math.min(1, opts.paceMul ?? 1);
    const vCurve = kmax > 1e-4 ? pace * (opts.cornerMul ?? 1) * Math.min(Math.sqrt((sp.latGrip * 0.82 * sk.corner) / kmax), (sp.turnRate * 0.78 * sk.corner) / kmax) : 999;
    let vTarget = Math.min(sp.maxSpeed * sk.speed * (opts.speedMul ?? 1), vCurve);
    if (this.physics.pull) vTarget = Math.min(vTarget, pace * this.pullSpeed(s, speed, sp, sk));
    if (opts.vCap != null) vTarget = Math.min(vTarget, opts.vCap);
    if (opts.aim) vTarget = opts.aim.v;
    if (Math.abs(diff) > 0.9) vTarget = Math.min(vTarget, 14);
    // waiting at a hazard's line (Game.aiTiming): stand still instead of creeping over it
    if (opts.hold) { car.steer = clamp(steer, -1, 1); car.throttle = 0; car.brake = speed > 1 ? 1 : 0; this.stuckT = 0; return; }
    if (car.surface === 'slick') vTarget = Math.min(vTarget, 22);

    car.steer = clamp(steer, -1, 1);
    if (speed > vTarget + 3) { car.throttle = 0; car.brake = clamp((speed - vTarget) / 10, 0.3, 1); }
    else if (speed > vTarget) { car.throttle = 0.2; car.brake = 0; }
    else { car.throttle = 1; car.brake = 0; }

    // stuck detection
    this.stuckCheck(dt, speed, diff);
  }

  // On an upright table (PhysicsWorld.pull): the pull helps or hurts the tyres in a corner, and braking on the way down
  // takes longer, so look further ahead and work back from the slowest corner.
  pullSpeed(s, speed, sp, sk) {
    const tr = this.track, g = this.physics.pull;
    let v = 999;
    for (let d = 0; d <= 16 + speed * 1.5; d += 3) {
      const i = tr.idx(s + d), k = tr.curv[i], a = Math.abs(k);
      if (a < 0.004) continue;
      const inward = (-tr.tz[i] * g.x + tr.tx[i] * g.z) * Math.sign(k), down = tr.tx[i] * g.x + tr.tz[i] * g.z;
      const c = Math.min(Math.sqrt(Math.max(20, sp.latGrip * 0.8 * sk.corner + inward * 1.3) / a), (sp.turnRate * 0.76 * sk.corner) / a);
      v = Math.min(v, Math.sqrt(c * c + 2 * Math.max(15, sp.brake * 0.5 - Math.max(0, down) * 1.3) * Math.max(0, d - 5)));
    }
    return v;
  }

  stuckCheck(dt, speed, diff) {
    const car = this.car;
    if (car.throttle > 0.5 && speed < 2.5) this.stuckT += dt; else this.stuckT = Math.max(0, this.stuckT - dt * 2);
    if (this.stuckT > 0.9) {
      this.stuckT = 0; this.reverseT = 0.75 + this.r() * 0.3;
      this.reverseSteer = diff > 0 ? -1 : 1;
    }
  }

  // Drift cars: slide through the bigger corners (a brake tap while steering), steer the slide so its path
  // reaches the racing line, steer out when the corner is over (that fires the boost). Returns true when it
  // drove the car this step.
  driftDrive(dt, speed, s, tgt, opts = {}) {
    const car = this.car, tr = this.track, sp = car.spec, d = car.drift;
    this.driftCool = Math.max(0, (this.driftCool || 0) - dt);
    car.noDriftTap = true; // braking for a corner is not a drift unless decided below
    if (d) {
      const th = Math.atan2(car.vz, car.vx), v = Math.hypot(car.vx, car.vz);
      const dx = tgt.x - car.x, dz = tgt.z - car.z, L = Math.max(4, Math.hypot(dx, dz));
      // pure pursuit on the path (not the body, which points into the corner): the turn rate that reaches tgt
      const want = (2 * v * Math.sin(wrapAngle(Math.atan2(dz, dx) - th))) / L;
      const g = Math.min(1, v / 9) * (1 - 0.32 * Math.min(1, v / sp.maxSpeed));
      const q = (want * d.dir) / Math.max(0.1, sp.turnRate * g); // share of the grip turn rate, into the slide
      // the corner is over when the road ahead has stopped turning our way and the slide points down it
      let ahead = 0;
      for (let x = 2; x <= 14; x += 2) ahead += tr.curv[tr.idx(s + x)] * 2 * d.dir;
      const align = Math.abs(wrapAngle(tr.at(s + 8).angle - th));
      // ...or when the slide turns far tighter than the line wants, or has run off the inside of the road
      const p = tr.at(s), lat = (car.x - p.x) * p.nx + (car.z - p.z) * p.nz;
      const inside = lat * d.dir > tr.w[tr.idx(s)] / 2 - 0.5;
      if (d.t > 0.35 && ahead < 0.1 && (align < 0.2 || q < 0.1)) car.steer = -d.dir; // steer out (boost)
      else if (d.t > 0.2 && (q < -0.1 || inside)) car.steer = -d.dir;
      else car.steer = d.dir * clamp((q - DRIFT.turn[0]) / DRIFT.turn[1], -0.28, 1);
      // pace as on grip: the catch-up ease-off and the cool-down lap ask for less
      const cap = sp.maxSpeed * this.skill.speed * (opts.speedMul ?? 1) * Math.min(1, opts.paceMul ?? 1);
      car.throttle = v > cap ? 0.2 : 1;
      car.brake = q > DRIFT.turn[0] + DRIFT.turn[1] + 0.2 && v > 24 ? 0.5 : 0; // too fast for the corner: scrub speed
      this.stuckT = 0;
      return true;
    }
    // start a slide at the entry of a corner that turns far enough
    if (this.driftCool > 0 || speed < 26 || car.stun > 0 || car.airborne) return false;
    let turn = 0, near = 0;
    for (let x = 4; x <= 34; x += 2) { const k = tr.curv[tr.idx(s + x)] * 2; turn += k; if (x <= 12) near += k; }
    if (Math.abs(turn) < 0.75 || Math.abs(near) < 0.12 || Math.sign(near) !== Math.sign(turn)) return false;
    // cars that only drift in Pro (spec.proDrift): only where the road is wide enough to slide without going over (a world may say how wide: def.aiDriftWidth)
    if (sp.proDrift) { for (let x = 0; x <= 34; x += 4) if (tr.w[tr.idx(s + x)] < (this.driftWidth ?? 15.5)) return false; }
    if (car.brakePrev > 0.3) { car.brake = 0; car.throttle = 0.6; car.steer = Math.sign(turn); return true; } // let go first
    this.driftCool = 1.2;
    if (this.r() > this.skill.drift * (this.driftMul ?? 1)) return false; // a world may make its computer drivers slide less (def.aiDrift)
    car.steer = Math.sign(turn); car.throttle = 1; car.brake = 1; car.noDriftTap = false; // the tap (the next step lets go)
    return true;
  }
}
