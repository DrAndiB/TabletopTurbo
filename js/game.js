// Game state: loading a world, the race loop, head-to-head elimination, race mode, time trial, scoring,
// and the arcade layer (catch-up, slipstream, turbo starts, crash juice).
import * as THREE from '../vendor/three.bundle.js';
import { Track } from './track.js';
import { PhysicsWorld, Car, VEHICLES, DRIFT } from './physics.js';
import { buildCar, syncCar, disposeCar, showCar, loadCarModel } from './cars.js';
import { AIDriver } from './ai.js';
import { makeKit } from './kit.js';
import { SkidMarks, WetTracks, Particles } from './fx.js';
import { PLAYER_COLORS, clamp, damp, smoothstep, wrapAngle } from './util.js';
import { XMAS } from './edition.js';
import { Collect } from './collect.js';
import { Snowfall } from './snow.js';
import { loadBest, saveBest, clearBest, encodeGhost, decodeGhost, GHOST_HZ, formatTime, loadPace, savePace, awardStars } from './records.js';

const STEP = 1 / 120;
const SIMPLE_PROPS = new URLSearchParams(location.search).get('props') === 'old'; // ?props=old: scenery built in code, to compare
const GHOST_OPACITY = 0.45;
// seconds of the followed car's sideways speed the camera looks ahead on a phone held upright (updateCamera)
const CAM_LEAD = 0.22;
// The camera for one human driver (soloFocus): how far down the road it looks (seconds at the car's speed, within
// min..max track units), the share of the screen the car and that stretch must fit in, and how far the view may
// widen for it (phone held flat, held upright).
const SOLO_CAM = { secs: 1.05, min: 16, max: 48, inner: 0.64, widen: 1.3, widenUp: 1.5, trail: 0.8 };
// "Matched" computer drivers (one human, races and championships): Hard drivers whose pace on each table follows
// the player's results. Level 0 is a Hard driver's pace, a level is `step` of it, on the straights and (a `corner`
// share of it, at most `cornerMax`) through the corners. After a race the level moves by how far from a dead heat
// (`aim` seconds) the player finished (`perSec` levels per second, at most `maxMove`, `place` more per place lost),
// and every other table the player has raced moves by `share` of that, so the drivers keep up with the player
// everywhere. A table never raced starts at the average of the others. During a race, drivers behind the player
// get up to `push` more speed, growing with the gap (full at `pushFull` track units), so a lead has to be defended.
// Catch-up is off with Matched drivers: they already adjust to the player.
export const MATCH = { step: 0.015, min: -8, max: 16, aim: 0, perSec: 0.9, maxMove: 4, place: 0.4, share: 0.35, base: 1, corner: 0.6, cornerMax: 1.08, push: 0.1, pushFull: 70 };
// Pro championships (unlocked per cup by winning it): Pro drivers (ai.js) `extra` Matched levels above the player's
// level on each table (`floor` to `max`), racing the player hard; the close camera of old (no look-ahead), no
// catch-up; on these vehicles a brake tap while steering kicks the car into a slide (steer out of it to boost, as in
// the Drift Cup); each wall hit scrubs `wallScrub` of the speed along the wall instead of 0.12. Pro results don't move
// the Matched levels. Same cars for everyone (1.9.1): a Pro driver's top speed and pull are at most `topMax` of the
// car's own (the player's car has none of it), so its pace shows in the corners (MATCH.corner, up to `cornerMax`) and
// a car that got away can be caught on the straights, in its slipstream. A Pro driver well ahead of the best human
// (fading in from `easeFrom` to `easeFull` track units) gets no slipstream, or a pack would tow itself away at up to 10 %
// above its cars' top speed, and eases off by up to `ease` on straights and in corners, on top of the caps above: a lost
// lead can be won back, and near the player it races at full pace.
export const PRO = { extra: 2, floor: 2, max: 10, topMax: 1.025, cornerMax: 1.08, ease: 0.07, easeFrom: 15, easeFull: 60, wallScrub: 0.22, drift: ['sports', 'formula', 'rally', 'buggy', 'truck', 'monster', 'suv', 'rover', 'snowmobile', 'drifter'] };

// Catch-up (rubber-banding). Humans behind the leader get more top speed (and a bit more pull),
// growing with the gap; CPU cars ahead of the best-placed human ease off (straights and corners);
// CPU cars far behind the leader get a small push so the pack stays together.
// Gaps are in track units: full effect at `full` (race) or `fullH2H` (head-to-head, where ~30 units
// behind is already near the screen edge).
export const CATCHUP = {
  off: null,
  mild: { human: 0.07, cpuEase: 0.07, cpuPush: 0.04 },
  strong: { human: 0.14, cpuEase: 0.14, cpuPush: 0.08 },
  full: 60, fullH2H: 30, rate: 2.5,
};

// Slipstream: close behind another car, inside a narrow cone, both at speed.
export const DRAFT = { range: 14, minBehind: 3, halfWidth: 1.4, spread: 0.08, minSpeed: 20, build: 0.4, fade: 0.15, top: 0.10, accel: 0.4 };

// Turbo start: gas pressed in the last `window` s before GO (or within `grace` after it).
// Gas held since before the last beep (`early` s before GO) bogs the car down (full countdowns only).
// cpu: [turbo chance, bog chance] per skill.
export const TURBO = {
  window: 0.3, grace: 0.06, early: 1.0, dur: 1.2, top: 0.15, accel: 1.0, bogDur: 0.9, bogAccel: 0.25,
  cpu: { easy: [0.15, 0.12], normal: [0.35, 0.06], hard: [0.6, 0.02], pro: [0.75, 0.01] },
};

// Stuck cars: less than `dist` units of progress along the track in `time` s puts the car back on the road
// (the hint for humans shows from `hint` s). Worlds pause the timer with e.holdT while a car waits at a
// closed crossing or gate.
export const STUCK = { time: 6, dist: 3, hint: 3 };
// After the last human finishes a race, the rest get up to `wait` s to finish too.
export const FINISH = { wait: 8, party: 1.5 };
// No gains across the infield: progress made while a car is entirely off the road (`margin` past its edge) has to
// be paid for in distance driven (`slack` allows the inside of ordinary curves). More than `gain` units ahead of
// that is a cut; the tally fades by `decay` units/s near the road. A world can set `maxCutGain` (Infinity: off).
// Warning markers for hazards off screen (Game.updateHazardMarks): how far down the road, how many at once, and how
// many seconds ahead aiHazards() are checked
const HAZ = { ahead: 80, max: 3, soon: 1.2, merge: 30 };
// `warn`: people are told this many s ahead when the way they are going would be one.
export const CUT = { margin: 2.5, slack: 0, gain: 12, decay: 6, warn: 0.7 };

// touch and Easy-keys drivers accelerate by themselves; they time a turbo start with a separate launch press
const autoGas = (d) => d.type === 'simple' || d.type === 'touch';
// drift sparks: blue at the first charge level, orange at the second
const DRIFT_SPARK = [0xffffff, 0x58c8ff, 0xffa020];

export class Game {
  constructor(renderer, input, sound, hud) {
    this.R = renderer; this.input = input; this.sound = sound; this.hud = hud;
    this.state = 'idle'; // idle | countdown | race | roundEnd | matchEnd | paused | attract
    this.world = null;
    this.cars = [];
    this.time = 0;
    this.acc = 0;
    this.tmpV = new THREE.Vector3();
    this.camX = 0; this.camZ = 0; this.camW = 90; this.camLead = 0;
    this.onMatchEnd = null;
    this.log = null; // a RaceLog (js/log.js) while a race is being logged: it listens, nothing here depends on it
    this.debug = { freeze: false };
    this.catchup = 'mild';
    this.cpuTopMax = Infinity;
    this.shake = 0;
    this.tt = null;
    this.ghostModel = null;
    try { this.reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) { this.reduceMotion = false; }
  }

  // ---------- world loading ----------
  async loadWorld(def, settings = {}) {
    this.unloadWorld();
    this.def = def;
    const sounds = this.sound.preload(def.sound || def.id, def.vehicle || 'sports'); // recordings load while the world builds
    const cars = loadCarModel(def.vehicle || 'sports'); // so does the vehicle's model
    const track = new Track(def.track.points, { width: def.track.width ?? 14 });
    this.track = track;
    const physics = new PhysicsWorld(track, {
      bounds: def.bounds, fallOffEdges: def.fallOffEdges ?? true, floorY: def.floorY ?? -70, offroad: def.offroad || null, gravity: def.gravity ?? 1,
    });
    this.physics = physics;
    const kit = makeKit({ scene: this.R.scene, track, physics, quality: this.R.quality, seed: def.seed ?? 7 });
    this.kit = kit;
    kit.simpleProps = SIMPLE_PROPS;
    this.R.setLighting(def.lighting || {});
    await def.build(kit, settings);
    this.skids = new SkidMarks(kit.group);
    if (def.skidColor) this.skids.setColor(def.skidColor);
    const liquids = [...new Set(physics.surfaces.map((q) => q.liquid).filter(Boolean))];
    this.wet = liquids.length ? new WetTracks(kit.group) : null;
    this.sound.setLiquids(liquids);
    this.particles = new Particles(kit.group);
    this.updateParticleScale();
    this.world = def;
    this.startS = def.track.startS ?? 0;
    // Gudde Rutsch!: golden Boxemännercher to collect on every table
    if (XMAS) { this.collect = this.collect || new Collect(this, this.collectLabels); this.collect.build(); }
    if (def.snow) this.snow = new Snowfall(this.R);
    this.camX = track.x[0]; this.camZ = track.z[0];
    await sounds;
    await cars;
  }

  // Rebuild every car on the spot, after setSimpleCars() (?cars=switch).
  swapCars() {
    const scene = this.R.scene;
    for (const e of this.cars) {
      const old = e.model;
      e.model = buildCar(this.def.vehicle || 'sports', e.color, e.colorIndex + 1);
      if (this.def.headlights) addHeadlights(e.model, this.def.headlights);
      scene.remove(old.root); scene.remove(old.shadow); disposeCar(old);
      scene.add(e.model.root); scene.add(e.model.shadow);
      syncCar(e.model, e.car, this.time);
    }
    if (this.ghostModel) this.buildGhostModel(this.cars[0].colorIndex);
  }

  unloadWorld() {
    for (const c of this.cars) { this.R.scene.remove(c.model.root); this.R.scene.remove(c.model.shadow); disposeCar(c.model); }
    this.cars = [];
    this.removeGhostModel();
    this.tt = null;
    if (this.collect) this.collect.clear();
    if (this.snow) { this.snow.dispose(); this.snow = null; }
    if (this.kit) this.kit.dispose();
    this.R.roll = 0;
    if (this.def && this.def.unload) this.def.unload(); // the world drops its own references (see kit.dispose)
    this.kit = null; this.world = null;
  }

  updateParticleScale() {
    if (!this.particles) return;
    const h = this.R.renderer.domElement.height;
    this.particles.setScale(h / (2 * Math.tan(THREE.MathUtils.degToRad(this.R.camera.fov) / 2)));
  }

  // Distance past the start/finish line (laps are counted where the line is drawn, at startS).
  relS(s) { const L = this.track.length; return (((s - this.startS) % L) + L) % L; }
  humanCount() { return this.cars.filter((e) => e.human).length; }

  // ---------- match setup ----------
  // drivers: [{type:'keys'|'simple'|'pad'|'touch'|'cpu', slot, pad, color}]
  // mode: 'h2h' | 'race' | 'tt' (time trial, one driver)
  startMatch({ drivers, mode = 'h2h', pointsToWin = 5, laps = 3, skill = 'normal', catchup = 'mild', pro = false }) {
    this.driftHintAt = 0;
    for (const c of this.cars) { this.R.scene.remove(c.model.root); this.R.scene.remove(c.model.shadow); disposeCar(c.model); }
    this.launchHintShown = false;
    this.mode = mode;
    this.pointsToWin = pointsToWin;
    this.laps = laps;
    this.skillSetting = skill;
    this.stars = null;
    const solo = mode === 'race' && drivers.filter((d) => d.type !== 'cpu').length === 1;
    // Pro (championships with one human, see PRO): Pro drivers a few levels above the player's Matched level here,
    // the close camera, no catch-up, drifting on every table, walls that cost more
    this.pro = !!pro && solo;
    // 'auto' = Matched: Hard drivers, their pace on this table set from the player's results (see MATCH)
    this.matched = !this.pro && skill === 'auto' && solo;
    if (this.pro) skill = 'pro';
    else if (skill === 'auto') skill = this.matched ? 'hard' : 'normal';
    this.skill = skill;
    this.paced = this.matched || this.pro;
    this.paceLevel = this.matched ? loadPace(this.def.id)
      : this.pro ? clamp(loadPace(this.def.id) + PRO.extra, PRO.floor, PRO.max) : 0;
    // CPU top speed and pull: at most this share above the car's own (Pro: same cars for everyone)
    this.cpuTopMax = this.pro ? PRO.topMax : Infinity;
    this.paceMul = this.paced ? MATCH.base * (1 + MATCH.step * this.paceLevel) : 1;
    this.catchup = this.paced ? 'off' : CATCHUP[catchup] ? catchup : 'off';
    this.noSoloCam = this.pro;
    this.physics.wallScrub = this.pro ? PRO.wallScrub : null;
    if (mode === 'tt') drivers = drivers.slice(0, 1);
    const vtype = this.def.vehicle || 'sports';
    this.cars = drivers.map((d, i) => {
      const spec = { ...VEHICLES[vtype], ...(this.def.spec || {}) }; // a world may retune its vehicle (def.spec)
      if (this.pro && PRO.drift.includes(vtype) && !spec.drift) { spec.drift = true; spec.proDrift = true; }
      const car = new Car(spec, i);
      const colorDef = PLAYER_COLORS[d.color];
      const model = buildCar(vtype, colorDef, d.color + 1);
      if (this.def.headlights) addHeadlights(model, this.def.headlights);
      this.R.scene.add(model.root); this.R.scene.add(model.shadow);
      const ent = {
        car, model, driver: d, color: colorDef, colorIndex: d.color, human: d.type !== 'cpu',
        name: d.type === 'cpu' ? `CPU ${colorDef.name}` : `${colorDef.name}`,
        points: 0, out: false, finished: false, finishTime: 0, place: 0,
        trackI: 0, trackS: 0, lap: 0, maxLap: 0, progress: 0, lastGoodS: 0, offT: 0, respawnT: 0, lateral: 0,
        ai: d.type === 'cpu' ? Object.assign(new AIDriver(car, this.track, this.physics, skill, i + 1), { driftMul: this.def.aiDrift ?? 1, driftWidth: this.def.aiDriftWidth }) : null,
        lapStart: 0, bestLap: Infinity, midSeen: false,
        cu: 1, cuTarget: 1, away: 0, gasT0: null, turboGrace: 0, launch: null, whooshT: 0, rumbleT: 0,
        stuckT: 0, stuckP: 0, holdT: 0, gapLaps: null, cutGain: 0, cutX: 0, cutZ: 0,
      };
      car.ent = ent;
      return ent;
    });
    this.sound.behindMenu = false;
    this.sound.createEngines(this.cars.length, vtype);
    this.sound.prepareRace(this.def.sound || this.def.id);
    this.round = 0;
    this.raceTime = 0;
    this.finishOrder = [];
    this.raceDoneT = 0;
    this.waitT = 0; this.finishWatch = false; this.stuckResets = 0;
    this.shake = 0;
    this.removeGhostModel();
    this.tt = null;
    if (mode === 'tt') this.setupTimeTrial();
    this.placeGrid(this.startS, null, 0);
    this.snapCamera();
    this.beginCountdown(true);
    if (this.collect) this.collect.reset();
  }

  // Line the cars up behind s0 (2 x 2 grid). baseProg = race progress at s0, so lap counts stay
  // consistent even when the grid straddles the start/finish line.
  placeGrid(s0, front, baseProg = 0) {
    const order = [...this.cars];
    if (front) { order.splice(order.indexOf(front), 1); order.unshift(front); }
    const tr = this.track, L = tr.length;
    order.forEach((e, k) => {
      let back, lat;
      if (this.mode === 'tt') { back = 10; lat = 0; } // a short run-up: the clock starts at the line
      else {
        const row = Math.floor(k / 2), col = k % 2;
        back = row * 7.5 + col * 2.5;
        const w = tr.at(s0 - back).w;
        lat = (col === 0 ? -1 : 1) * Math.min(3.2, w / 2 - 2.2);
      }
      const p = tr.place(s0 - back, lat);
      e.car.place(p.x, p.z, p.angle);
      e.car.level = e.lvl = e.lastGoodL = tr.lv && tr.lv[tr.idx(s0 - back)] === 1 ? 1 : 0;
      e.car.y = e.car.groundY = this.physics.groundAt(p.x, p.z, e.car.level).g; // grid slots on a ramp or platform
      e.car.turbo = 0; e.car.bog = 0;
      e.out = false; e.offT = 0; e.respawnT = 0;
      const n = tr.nearest(p.x, p.z, -1, 120, e.car.level);
      e.trackI = n.i; e.trackS = n.s; e.lastGoodS = n.s;
      const r = this.relS(n.s);
      e.lap = Math.round((baseProg - back - r) / L);
      e.maxLap = e.lap; e.midSeen = false;
      e.progress = e.lap * L + r;
      e.car.trackS = n.s;
      e.car.ghost = 0;
      e.gasT0 = null; e.turboGrace = 0; e.launch = null;
      this.clearStuck(e); e.holdT = 0; e.cutGain = 0; e.cutX = p.x; e.cutZ = p.z;
      if (e.ai) { e.ai.stuckT = 0; e.ai.reverseT = 0; e.ai.avoid = 0; }
      this.skids?.break(e.car.index + 'l'); this.skids?.break(e.car.index + 'r');
    });
  }

  beginCountdown(full) {
    this.state = 'countdown';
    this.countT = full ? 3.2 : 1.8;
    this.countFull = full;
    this.lastBeep = null;
    this.roundTime = 0;
    this.hud.message(full ? '' : 'Ready…', null);
    this.launchHint = this.cars.some((e) => e.driver.type === 'touch');
  }

  snapCamera() {
    const f = this.cameraFocus();
    this.camX = f.x; this.camZ = f.z; this.camW = f.w; this.camLead = 0;
    this.camY = this.def.camLift ? this.camHeight() : 0;
    this.R.placeCamera(this.camX, this.camZ, this.camW, this.camY);
  }

  // tables with real heights (def.camLift: share of it): the view rises with the cars it follows
  camHeight() {
    const list = this.cars.filter((e) => !e.out && (this.mode === 'h2h' || e.human) && e.car.state !== 'falling');
    if (!list.length) return this.camY || 0;
    return (this.def.camLift * list.reduce((a, e) => a + Math.max(0, e.car.y), 0)) / list.length;
  }

  // ---------- per-frame ----------
  update(dtReal) {
    if (!this.world) return;
    if (this.state === 'paused') { this.R.shake = 0; this.R.render(); return; }
    const dt = Math.min(dtReal, 0.05);
    this.acc += dt;
    let steps = 0;
    while (this.acc >= STEP - 1e-9 && steps < 8) { // (the margin: whole numbers of steps arrive as sums of floats)
      this.fixedStep(STEP);
      this.acc -= STEP; steps++;
    }
    if (steps === 8) this.acc = 0;
    this.particles.update(dt);
    this.updateCamera(dt);
    this.updateVisuals(dt);
    this.updateHazardMarks();
    this.updateAudio();
    this.hud.update(this);
    if (this.world.animate) this.world.animate(this.time, dt, this);
    if (this.collect) this.collect.animate(this.time);
    if (this.snow) this.snow.update(this.time);
    this.warnHazards();
    this.warnCuts(dt);
    this.shake *= Math.exp(-8 * dt);
    this.R.shake = this.reduceMotion ? 0 : this.shake;
    this.R.render();
  }

  // Early warning for a solo driver: a moving hazard that will be on the road when they get there (a world's
  // aiHazards() entry with `warn`, its name) is announced while it is still out of view, which on an upright
  // phone is under a second ahead.
  warnHazards() {
    const hz = this.def.aiHazards ? this.def.aiHazards() : null;
    if (!hz || !this.hud.status) return;
    let text = null;
    const humans = this.state === 'race' ? this.cars.filter((e) => e.human && !e.out && !e.finished) : [];
    if (humans.length === 1) {
      const e = humans[0], L = this.track.length, sp = Math.max(18, Math.hypot(e.car.vx, e.car.vz));
      for (const h of hz) {
        if (!h.warn) continue;
        const d = (((h.s - e.trackS) % L) + L) % L;
        if (d < 6 || d > sp * (h.early ?? 2.6)) continue;
        const eta = d / sp;
        const busy = h.warnBusy || h.busy; // a hazard may warn you about more than it makes the computer drivers wait for
        if (busy(this.time + eta) || busy(this.time + eta * 0.75)) { text = h.warn; break; }
      }
    }
    if (text !== this.hazWarn) { this.hazWarn = text; this.hud.status('hazard', text ? `⚠ ${text}` : null, '#ffd84a'); }
  }

  // Before a driver is put back for a shortcut (see CUT): follow the way the car is turning now for CUT.warn s, the way
  // fixedStep tracks it, and say so while it would be caught. In a hairpin that is all the notice there is: the nearest
  // road is suddenly the next stretch.
  warnCuts(dt) {
    if (!this.hud.status) return;
    for (const e of this.cars) {
      if (!e.human) continue;
      const on = this.state === 'race' && !e.out && !e.finished && this.cutAhead(e, dt);
      e.cutWarnT = on ? 0.6 : Math.max(0, (e.cutWarnT || 0) - dt); // (long enough to read)
      const show = e.cutWarnT > 0 && this.state === 'race';
      if (show !== !!e.cutWarn) { e.cutWarn = show; this.hud.status('cut' + e.colorIndex, show ? `⚠ ${this.humanCount() > 1 ? e.name + ': s' : 'S'}hortcut! Back to the road` : null, '#ffd84a'); }
    }
  }
  cutAhead(e, frame) {
    const c = e.car, tr = this.track, L = tr.length, v = Math.hypot(c.vx, c.vz), dt = 0.1;
    // how fast its path turns: in a slide the nose turns differently, so both have to lead across
    const dir = Math.atan2(c.vz, c.vx), turn = e.pathA == null || v < 12 ? 0 : clamp(wrapAngle(dir - e.pathA) / frame, -4, 4);
    e.pathA = dir; e.pathW = damp(e.pathW || 0, turn, 12, frame);
    if (c.state !== 'drive' || c.airborne || c.stun > 0 || v < 12 || Math.abs(e.lateral) < tr.w[e.trackI] / 2 - 0.5) { e.cutSure = 0; return false; }
    const caught = (w) => {
      let x = c.x, z = c.z, a = dir, i = e.trackI, s = e.trackS, gain = e.cutGain;
      for (let t = dt; t <= CUT.warn + 1e-6; t += dt) {
        a += w * dt; x += Math.cos(a) * v * dt; z += Math.sin(a) * v * dt;
        const n = tr.nearest(x, z, i, 120, c.level);
        let dp = n.s - s;
        if (dp > L / 2) dp -= L; else if (dp < -L / 2) dp += L;
        if (dp > (this.def.maxShortcut ?? 45)) return true;
        gain = Math.abs(n.lateral) > tr.w[n.i] / 2 + CUT.margin ? Math.max(0, gain + dp - v * dt) : Math.max(0, gain - CUT.decay * dt);
        if (gain > (this.def.maxCutGain ?? CUT.gain)) return true;
        i = n.i; s = n.s;
      }
      return false;
    };
    e.cutSure = caught(e.pathW) && caught(c.w) ? (e.cutSure || 0) + frame : 0;
    return e.cutSure > 0.04; // (not for a twitch)
  }

  // Advance the simulation without rendering (used by automated tests).
  simulate(seconds) {
    const n = Math.round(seconds / STEP);
    for (let i = 0; i < n; i++) {
      this.fixedStep(STEP);
      if (i % 4 === 0) { this.particles.update(STEP * 4); this.updateCamera(STEP * 4); this.updateVisuals(STEP * 4); }
    }
    this.hud.update(this);
  }

  fixedStep(dt) {
    this.time += dt;
    const P = this.physics;
    P.refreshColliderCache(); // boxes and heights of the colliders as they stand now, for the cars and the AI's probes
    const racing = this.state === 'race' || this.state === 'roundEnd' || this.state === 'attract';
    if (this.state === 'countdown') {
      const before = this.countT;
      this.countT -= dt;
      if (this.launchHint && !this.launchHintShown) { this.launchHintShown = true; this.hud.flash('Tap at GO for a turbo start!', '#fff4dc'); }
      this.launchHint = false;
      const n = Math.ceil(this.countT);
      if (this.countFull) {
        if (n !== this.lastBeep && n >= 1 && n <= 3) { this.lastBeep = n; this.sound.beep(false); this.hud.message(String(n), 'count'); }
      } else if (before > 1 && this.countT <= 1) {
        // short restart: one "set" beep a second before GO gives the turbo-start rhythm
        this.sound.beep(false); this.hud.message('Set…', null);
      }
      if (before > 0 && this.countT <= 0) {
        this.state = 'race';
        this.sound.beep(true);
        this.sound.raceGo(this);
        this.hud.message('GO!', 'go');
        setTimeout(() => { if (this.state === 'race') this.hud.message('', null); }, 700);
        this.launch();
        // drift cars: how to drift, once (after the launch flashes)
        if (!this.driftHintShown && this.cars.some((e) => e.human) && this.cars[0]?.car.spec.drift) this.driftHintAt = this.time + 1.6;
      }
    }
    if (racing) { this.raceTime += dt; this.roundTime += dt; }

    this.updateCatchUp(dt);
    this.updateDraft(dt);

    // controls
    const allCars = this.cars.map((x) => x.car);
    for (const e of this.cars) {
      const c = e.car;
      if (e.finished && this.mode === 'race') {
        // cool-down lap: finished cars keep rolling on autopilot instead of parking on the racing line
        if (!e.cooldown) e.cooldown = e.ai || new AIDriver(c, this.track, this.physics, 'easy', 90 + e.colorIndex);
        e.cooldown.update(dt, allCars, { speedMul: 0.7 });
      } else if (e.ai) {
        // Matched and Pro drivers above a Hard driver's pace also corner faster (MATCH.corner, up to cornerMax)
        const ease = 1 - PRO.ease * e.away;
        const cornerMul = this.paced ? Math.min(this.pro ? PRO.cornerMax : MATCH.cornerMax, 1 + Math.max(0, e.cu - 1) * MATCH.corner) : 1;
        e.ai.update(dt, allCars, { speedMul: Math.min(e.cu, this.cpuTopMax) * ease * this.boostTop(c), paceMul: e.cu, cornerMul: cornerMul * ease, paceLine: this.def.paceLine, aim: this.def.aiAim?.(e), ...this.aiDodge(e) });
      } else {
        const ctl = this.input.read(e.driver);
        c.throttle = ctl.throttle; c.brake = ctl.brake; c.steer = ctl.steer;
        // Easy keys and touch zones: both held is the brake. A drift car keeps steering with the key held first (a tap
        // of the other key kicks the slide that way); in a slide, rolling onto the other key steers out of it
        // (both still held while the tap is fresh is still the tap: keep steering into the slide)
        if (ctl.both && c.spec.drift) { if (c.drift) { c.brake = 0; c.steer = c.drift.t < DRIFT.tap ? ctl.both : -ctl.both; } else c.steer = ctl.both; }
        this.trackGas(e, autoGas(e.driver) ? ctl.launch : ctl.throttle);
      }
      if (!racing) {
        c.revs = c.throttle; c.throttle = 0; c.brake = 0; c.steer = 0;
        // held on the grid: don't let the CPU decide it is stuck and reverse at GO
        if (e.ai) { e.ai.stuckT = 0; e.ai.reverseT = 0; }
      }
    }
    if (this.driftHintAt && this.time >= this.driftHintAt && this.state === 'race' && this.cars[0]?.car.spec.drift) {
      this.driftHintAt = 0; this.driftHintShown = true;
      const has = (t) => this.cars.some((e) => e.human && e.driver.type === t);
      const tip = has('touch') ? 'Tap BRAKE while steering to drift!' : has('simple') ? 'Hold one arrow, tap the other to drift!' : 'Tap the brake while steering to drift!';
      this.hud.flash(tip, '#fff4dc');
    }
    for (const e of this.cars) {
      if (e.out) continue;
      const c = e.car;
      if (!racing && c.state === 'drive') { c.vx = c.vz = c.w = 0; c.drift = null; continue; } // held on the grid
      // humans get the catch-up bonus as more top speed and pull; CPU ease-off lives in the AI's pace
      const cu = e.human ? e.cu : Math.min(this.cpuTopMax, Math.max(1, e.cu));
      // (Pro's ease-off far ahead is on the car itself: a driver over its pace only lifts, which holds top speed)
      let top = this.boostTop(c) * cu * (1 - PRO.ease * e.away);
      let acc = this.boostAcc(c) * (1 + (cu - 1) * 1.5);
      if (P.paceAt) { const k = P.paceAt(c); top *= k; acc *= 0.4 + 0.6 * k; }
      P.stepCar(c, dt, { lateral: e.lateral, trackW: this.track.w[e.trackI], speedMul: top, accelMul: acc });
      if (c.turbo > 0) c.turbo = Math.max(0, c.turbo - dt);
      if (c.bog > 0) {
        c.bog = Math.max(0, c.bog - dt);
        c.slip = Math.max(c.slip, 24 * Math.min(1, c.bog / 0.3)); // wheelspin: squeal and rubber on the grid
      }
    }
    P.collideCars(this.cars.filter((e) => !e.out).map((e) => e.car));
    if (P.movers.length) P.updateMovers(this.time, dt);
    // (cars held on the grid during a countdown aren't carried round: a head-to-head round can restart on a turntable)
    if (P.spinners.length) { P.updateSpinners(this.time, dt); if (racing) P.carrySpinners(this.cars.filter((e) => !e.out).map((e) => e.car), dt); }
    // fixed-rate gameplay hook for worlds (currents, wind, force zones): tick(dt, time, game)
    if (this.def.tick && racingOrHeld(this.state)) this.def.tick(dt, this.time, this);
    if (this.collect) this.collect.step();
    P.stepDynamics(dt, this.cars.filter((e) => !e.out).map((e) => e.car));

    // track progress, laps, off-course and respawn
    const tr = this.track, L = tr.length;
    for (const e of this.cars) {
      if (e.out) continue;
      const c = e.car;
      if (c.state === 'drive') {
        const off = this.def.offRoadS?.(c); // off the road on purpose (the den under the short cut of The Big Cheese): the table says which point of the lap that is
        const n = off != null ? { i: tr.idx(off), s: tr.idx(off) * tr.ds, dist: 0, lateral: 0 } : tr.nearest(c.x, c.z, e.trackI, 120, c.level);
        // dropped to the floor below through a gap in the upper one: it drives on from there, further round the lap or
        // further back, still on the same lap
        if (tr.lv && c.level !== e.lvl) {
          e.lvl = c.level;
          if (Math.abs(n.s - e.trackS) > 30) {
            if (this.def.mayDrop && !this.def.mayDrop(e, n.s)) { this.caughtCutting(e, true); continue; }
            this.moveOn(e, n);
          }
        }
        // no extreme shortcuts: the nearest road point may only move on a little at a time. A big forward jump
        // means the car crossed the infield to a later part of the lap: put it back where it left the road.
        let skip = n.s - e.trackS;
        if (skip > L / 2) skip -= L; else if (skip < -L / 2) skip += L;
        if (Math.abs(skip) > (this.def.maxShortcut ?? 45) && (racing || this.state === 'countdown')) { this.caughtCutting(e, skip > 0); continue; }
        const prog0 = e.progress;
        const r0 = this.relS(e.trackS), r1 = this.relS(n.s);
        const dr = r1 - r0;
        if (dr < -L / 2) { e.lap++; this.onLap(e); }
        else if (dr > L / 2) { e.lap--; }
        if (r1 > L * 0.3 && r1 < L * 0.7) e.midSeen = true;
        e.trackI = n.i; e.trackS = n.s; e.lateral = n.lateral;
        e.progress = e.lap * L + r1;
        c.trackS = n.s;
        const w = tr.w[n.i];
        // ...nor smaller cuts across the inside of a hairpin or U-bend (see CUT)
        if (this.offRoadGain(e, n.lateral, w, e.progress - prog0, dt) && (racing || this.state === 'countdown')) { this.caughtCutting(e, true); continue; }
        if (this.state === 'race') this.log?.at(e);
        const limit = w / 2 + (this.def.offCourse ?? 14);
        if (Math.abs(n.lateral) < w / 2 + 1 && !c.airborne) { e.lastGoodS = n.s; e.lastGoodL = c.level; }
        if (Math.abs(n.lateral) > limit) e.offT += dt; else e.offT = Math.max(0, e.offT - dt * 2);
        if (e.offT > (c.airborne && c.spec.glide ? 2.6 : 1.6) && racing) { /* (more time to find the way back in the air) */ this.particles.emit(c.x, c.y + 1, c.z, { color: 0xffffff, n: 14, size: 2.2, life: 0.6, spread: 8, up: 4, grav: 0, grow: 2.5, alpha: 0.7 }); this.log?.lost(e, 'off'); this.respawn(e); }
        c.groundY = c.spec.glide && c.airborne ? this.physics.groundAt(c.x, c.z, c.level).g : c.y; // (a flying duck's shadow stays below)
      } else if (c.state === 'falling') {
        e.respawnT += dt;
        if (e.respawnT > (c.fallKind === 'hole' ? 0.9 : 1.25)) { this.log?.lost(e, 'fall'); this.respawn(e); }
      }
    }
    this.updateStuck(dt);
    if (this.tt) this.recordGhost(dt);

    // events -> sound + particles
    for (const ev of P.events) this.handleEvent(ev);
    P.events.length = 0;

    if (this.state === 'race') {
      if (this.mode === 'h2h') this.checkElimination(dt);
      else if (this.mode === 'race') this.checkRace(dt);
    }
    if (this.state === 'roundEnd') {
      this.roundEndT -= dt;
      if (this.roundEndT <= 0) this.nextRound();
    }
  }

  // Timed hazards a world lists in aiHazards() (a stretch of road [lo, hi] across, at arc length s, busy(t) while
  // it would hit a car): a computer driver that would arrive while one is busy steers for the free side, or slows
  // to arrive later when there is none (and counts as waiting, not stuck). One with `hit` is timed by aiTiming().
  aiDodge(e) {
    const list = this.def.aiHazards && this.def.aiHazards();
    if (!list || !list.length) return null;
    const c = e.car, tr = this.track, L = tr.length, v = Math.max(c.fwdSpeed, 12), t = this.time;
    const half = tr.w[e.trackI] / 2 - c.spec.r - 0.4;
    let out = null;
    for (const h of list) {
      const d = (((h.s - e.trackS) % L) + L) % L;
      if (h.ai === false) continue; // only there to warn people
      if (h.side != null) { if (d < 24 || L - d < h.run) { const side = typeof h.side === 'function' ? h.side(e) : h.side; if (side != null) { out = out || {}; out.lat = side; } } continue; } // a puddle: the better side to pass it on
      if (h.hit) {
        const past = d > 75 ? L - d : -d; // units past its line
        if (past < h.run) { const w = this.aiTiming(e, h, past); if (w) { out = Object.assign(out || {}, w); if (w.vCap != null) e.holdT = 0.25; } }
        continue;
      }
      if (d > 46 || d < 1.5) continue;
      const ta = d / v;
      if (!(h.busy(t + ta) || h.busy(t + ta + 0.3) || h.busy(t + Math.max(0, ta - 0.2)))) continue;
      const left = h.lo - 1.3 + half, right = half - h.hi - 1.3;
      out = out || {};
      if (Math.max(left, right) >= 0.5) out.lat = right >= left ? (h.hi + 1.3 + half) / 2 : (h.lo - 1.3 - half) / 2;
      else { out.vCap = Math.min(out.vCap ?? Infinity, Math.sqrt(2 * 40 * Math.max(0, d - 7))); e.holdT = 0.25; }
    }
    return out;
  }

  // A hazard on a whole stretch of road, `run` units from its line h.s on: hit(t, u, lat) says whether it would touch a
  // car u units past the line and lat across the road at time t. A computer driver keeps to its racing line if that
  // stays clear all the way, else takes the nearest of `lanes` that does, else slows down to come when the racing line
  // is clear; with `stop` it stands still that far short of the line if it has to (vCap 0). past: units past the line
  // (negative: still to go). Returns what to change ({ lat } or { vCap }), or null: drive on.
  aiTiming(e, h, past) {
    const c = e.car, t = this.time, acc = c.spec.accel * 0.85, top = c.spec.maxSpeed * (h.pace ?? 0.88), v0 = clamp(c.fwdSpeed, 0, top);
    const tTop = (top - v0) / acc, dTop = (top * top - v0 * v0) / (2 * acc);
    const need = (x) => (x < dTop ? (Math.sqrt(v0 * v0 + 2 * acc * x) - v0) / acc : tTop + (x - dTop) / top); // seconds for x units
    const step = h.step ?? 5, from = Math.max(0, past), n = Math.ceil((h.run - from) / step);
    const at = this.aiAt || (this.aiAt = []), line = this.aiLine || (this.aiLine = []);
    for (let i = 0; i <= n; i++) { at[i] = need(from + i * step - past); line[i] = e.ai.lineOffset(h.s + from + i * step); }
    const clear = (lane, late) => {
      for (let i = 0; i <= n; i++) {
        const reach = 0.3 * (from + i * step - past); // (it takes some road to get over there)
        if (h.hit(t + late + at[i], from + i * step, e.lateral + clamp((lane ?? line[i]) - e.lateral, -reach, reach))) return false;
      }
      return true;
    };
    if (clear(null, 0)) { e.aiLane = null; return null; }
    if (e.aiLane != null && clear(e.aiLane, 0)) return { lat: e.aiLane };
    let best = null;
    for (const l of h.lanes) if ((best == null || Math.abs(l - e.lateral) < Math.abs(best - e.lateral)) && clear(l, 0)) best = l;
    e.aiLane = best;
    if (best != null) return { lat: best };
    const d = -past - (h.stop ?? 0);
    if (past > -10 && h.stop == null || past > 0) { // too late to wait: make for the lane that is clear next
      for (let late = 0.2; late < 1.5; late += 0.2) for (const l of h.lanes) if (clear(l, late)) return { lat: l };
      return null;
    }
    if (h.stop != null && d < 0.5) return { vCap: 0, hold: true };
    let late = 0.3;
    while (late < 8 && !clear(null, late)) late += 0.3;
    const v = -past / (at[0] + late);
    return { vCap: h.stop == null ? Math.max(12, v) : Math.min(Math.sqrt(2 * 40 * d), v) };
  }

  // ---------- arcade layer ----------
  updateCatchUp(dt) {
    const lvl = this.mode === 'tt' || this.state === 'attract' ? null : CATCHUP[this.catchup];
    let leadP = -Infinity, bestH = -Infinity, humans = 0;
    for (const e of this.cars) {
      if (e.out || e.finished) continue;
      leadP = Math.max(leadP, e.progress);
      if (e.human) { humans++; bestH = Math.max(bestH, e.progress); }
    }
    const full = this.mode === 'h2h' ? CATCHUP.fullH2H : CATCHUP.full;
    const k = 1 - Math.exp(-CATCHUP.rate * dt);
    for (const e of this.cars) {
      let t = 1;
      if (lvl && humans && !e.out && !e.finished && this.state !== 'countdown') {
        if (e.human) t = 1 + lvl.human * smoothstep(6, full, leadP - e.progress);
        else {
          const lead = e.progress - bestH;
          if (lead > 0) t = 1 - lvl.cpuEase * smoothstep(4, full, lead);
          else t = 1 + lvl.cpuPush * smoothstep(full * 0.7, full * 1.8, leadP - e.progress);
        }
      }
      if (!e.human) {
        t *= this.paceMul || 1;
        if (this.paced && humans && !e.out && !e.finished && this.state !== 'countdown') t *= 1 + MATCH.push * smoothstep(8, MATCH.pushFull, bestH - e.progress);
      }
      e.cuTarget = t;
      e.cu += (t - e.cu) * k;
      // Pro: 0 near the best human, 1 far ahead (see PRO)
      const away = this.pro && !e.human && humans && !e.out && !e.finished ? smoothstep(PRO.easeFrom, PRO.easeFull, e.progress - bestH) : 0;
      e.away += (away - e.away) * k;
    }
  }

  // Slipstream: build up over DRAFT.build s inside the cone behind another car, fade fast outside it.
  updateDraft(dt) {
    const list = this.cars;
    for (const e of list) {
      const a = e.car;
      let target = 0;
      if (!e.out && a.state === 'drive' && !a.airborne && a.speed > DRAFT.minSpeed && this.state !== 'countdown') {
        const ac = Math.cos(a.angle), as = Math.sin(a.angle);
        for (const o of list) {
          if (o === e || o.out) continue;
          const b = o.car;
          if (b.state !== 'drive' || b.speed < DRAFT.minSpeed || Math.abs(a.y - b.y) > 2) continue;
          const bc = Math.cos(b.angle), bs = Math.sin(b.angle);
          if (ac * bc + as * bs < 0.8) continue; // heading the same way
          const dx = a.x - b.x, dz = a.z - b.z;
          const behind = -(dx * bc + dz * bs);
          if (behind < DRAFT.minBehind || behind > DRAFT.range) continue;
          const side = Math.abs(-dx * bs + dz * bc);
          if (side > DRAFT.halfWidth + behind * DRAFT.spread) continue;
          target = Math.max(target, behind < 9 ? 1 : 1 - ((behind - 9) / (DRAFT.range - 9)) * 0.5);
        }
      }
      target *= 1 - e.away;
      const was = a.draft;
      if (target > a.draft) a.draft = Math.min(target, a.draft + dt / DRAFT.build);
      else a.draft = Math.max(target, a.draft - dt / DRAFT.fade);
      e.whooshT = Math.max(0, e.whooshT - dt);
      if (was < 0.6 && a.draft >= 0.6 && e.whooshT <= 0) {
        e.whooshT = 1.5;
        if (e.human || this.onScreen(a.x, a.y, a.z, 0)) this.sound.whoosh(this.panOf(a.x, a.z), e.human ? 1 : 0.35);
      }
    }
  }

  boostTop(c) { return (1 + DRAFT.top * c.draft) * (1 + TURBO.top * Math.min(1, c.turbo / 0.3)); }
  boostAcc(c) { return (1 + DRAFT.accel * c.draft) * (1 + TURBO.accel * Math.min(1, c.turbo / 0.3)) * (c.bog > 0 ? TURBO.bogAccel : 1); }

  // gas timing during the countdown (turbo start / too early); auto-gas drivers pass their launch press
  trackGas(e, thr) {
    if (this.state === 'countdown') {
      if (thr > 0.5) { if (e.gasT0 == null) e.gasT0 = this.time; } else e.gasT0 = null;
    } else if (e.turboGrace > 0) {
      e.turboGrace -= STEP;
      if (thr > 0.5) { e.turboGrace = 0; this.giveTurbo(e); }
    }
  }

  // GO: hand out turbo starts and bogged launches
  launch() {
    for (const e of this.cars) {
      const c = e.car;
      c.turbo = 0; c.bog = 0; e.turboGrace = 0; e.launch = null;
      if (e.out || c.state !== 'drive') continue;
      if (e.ai) {
        const p = TURBO.cpu[this.skill] || TURBO.cpu.normal;
        const r = e.ai.r();
        if (r < p[0]) this.giveTurbo(e);
        else if (this.countFull && r < p[0] + p[1]) this.giveBog(e);
      } else {
        if (e.gasT0 != null) {
          const held = this.time - e.gasT0;
          if (held <= TURBO.window + 1e-6) this.giveTurbo(e);
          else if (held > TURBO.early && this.countFull) this.giveBog(e);
        } else e.turboGrace = TURBO.grace;
      }
      e.gasT0 = null;
    }
  }

  giveTurbo(e) {
    const c = e.car;
    c.turbo = TURBO.dur; c.bog = 0; e.launch = 'turbo';
    this.log?.launch(e, 'turbo');
    this.exhaust(c, 1, 8);
    if (e.human) {
      this.sound.turbo(this.panOf(c.x, c.z));
      this.hud.flash(this.humanCount() > 1 ? `${e.name}: Turbo start!` : 'Turbo start!', e.color.hex);
      this.rumble(e, 0.35, 250);
    }
  }

  giveBog(e) {
    const c = e.car;
    c.bog = TURBO.bogDur; c.turbo = 0; e.launch = 'bog';
    this.log?.launch(e, 'bog');
    if (e.human) {
      this.sound.bog(this.panOf(c.x, c.z));
      this.hud.flash(this.humanCount() > 1 ? `${e.name}: Too early!` : 'Too early!', e.color.hex);
      this.rumble(e, 0.7, 350);
    }
  }

  // flame and smoke from the exhaust (turbo)
  exhaust(c, k = 1, n = 1) {
    const cs = Math.cos(c.angle), sn = Math.sin(c.angle);
    const x = c.x - cs * c.spec.len * 0.52, z = c.z - sn * c.spec.len * 0.52, y = c.y + 0.55;
    for (let i = 0; i < n; i++) {
      // a hot core and an orange lick that stay close behind the car, then a grey puff
      this.particles.emit(x, y, z, { color: 0xfff1a8, size: 0.9 * k, life: 0.12, spread: 1.2, up: 0.4, grav: 0, grow: 0.7, alpha: 1, vx: c.vx * 0.85 - cs * 5, vz: c.vz * 0.85 - sn * 5 });
      this.particles.emit(x - cs * 0.4, y, z - sn * 0.4, { color: Math.random() < 0.5 ? 0xff8a1e : 0xffb23a, size: 1.35 * k, life: 0.2, spread: 2.5, up: 0.8, grav: 0, grow: 0.5, alpha: 0.95, vx: c.vx * 0.75 - cs * 8, vz: c.vz * 0.75 - sn * 8 });
      if (Math.random() < 0.6) this.particles.emit(x, y + 0.2, z, { color: 0x8d8a86, size: 1.4 * k, life: 0.6, spread: 3, up: 1.6, grav: -2, grow: 2.6, alpha: 0.35, vx: c.vx * 0.3 - cs * 6, vz: c.vz * 0.3 - sn * 6 });
    }
  }

  addShake(a) { if (this.state !== 'attract') this.shake = Math.min(1.1, Math.max(this.shake, a)); }

  // gamepad rumble for a human driver on a pad (guarded: not every browser/pad supports it)
  rumble(e, strength, ms = 120) {
    if (!e || !e.human || e.driver.type !== 'pad') return;
    const now = performance.now();
    if (now - e.rumbleT < 90) return;
    e.rumbleT = now;
    try {
      const p = this.input.pad(e.driver.pad);
      const act = p && p.vibrationActuator;
      if (act && act.playEffect) {
        const r = act.playEffect('dual-rumble', { startDelay: 0, duration: Math.round(ms), weakMagnitude: Math.min(1, strength * 0.8), strongMagnitude: Math.min(1, strength) });
        if (r && r.catch) r.catch(() => {});
      }
    } catch (err) { /* no rumble */ }
  }

  // big hits: crunch, camera shake (stronger when a human is involved), rumble for the humans involved
  crashJuice(ev, pan) {
    const s = ev.strength;
    if (s < 15) return;
    const a = ev.car && ev.car.ent, b = ev.other && ev.other.ent;
    const human = (a && a.human) || (b && b.human);
    const k = clamp((s - 15) / 35, 0, 1);
    this.addShake((human ? 1 : 0.45) * (0.25 + 0.75 * k));
    if (s > 24) this.sound.crunch(s, pan, ev.other ? (ev.car.spec.carBounce ? null : 'car') : ev.mat);
    for (const e of [a, b]) if (e && e.human) this.rumble(e, 0.25 + 0.75 * k, 90 + 170 * k);
  }

  onLap(e) {
    if (e.lap <= e.maxLap) return; // crossing the line again after backing over it
    e.maxLap = e.lap;
    if (this.mode === 'tt') { this.onTimeTrialLap(e); return; }
    if (this.mode !== 'race') return;
    const lapTime = this.raceTime - e.lapStart;
    if (e.lap > 0 && lapTime < e.bestLap) e.bestLap = lapTime;
    if (e.lap > 0 && !e.finished) this.log?.lap(e, lapTime);
    e.lapStart = this.raceTime;
    if (e.lap >= this.laps && !e.finished) {
      e.finished = true; e.finishTime = this.raceTime;
      this.finishOrder.push(e);
      e.place = this.finishOrder.length;
      if (e.human) { this.sound.roundWin(); this.hud.flash(`${e.name} finishes ${ordinal(e.place)}!`, e.color.hex); }
    } else if (e.human && e.lap > 0 && e.lap === this.laps - 1) {
      this.hud.flash('Final lap!', e.color.hex);
      this.sound.finalLapReached();
    }
  }

  // Progress gained while entirely off the road beyond what the distance driven explains. True: caught cutting.
  offRoadGain(e, lateral, w, dp, dt) {
    const c = e.car, moved = Math.hypot(c.x - e.cutX, c.z - e.cutZ);
    e.cutX = c.x; e.cutZ = c.z;
    // (not while airborne or knocked loose by a crash or a kicker: the driver isn't steering then)
    if (Math.abs(lateral) > w / 2 + CUT.margin && !c.airborne && !(c.stun > 0)) e.cutGain = Math.max(0, e.cutGain + dp - moved * (1 + CUT.slack));
    else e.cutGain = Math.max(0, e.cutGain - CUT.decay * dt);
    if (e.cutGain <= (this.def.maxCutGain ?? CUT.gain)) return false;
    e.cutGain = 0;
    return true;
  }

  // On another stretch of the lap in one go, as the table means it (the lower floor of The Big Cheese).
  moveOn(e, n) {
    const L = this.track.length, was = e.progress;
    e.trackI = n.i; e.trackS = n.s; e.car.trackS = n.s; e.lateral = n.lateral;
    e.progress = e.lap * L + this.relS(n.s);
    e.cutGain = 0; e.cutX = e.car.x; e.cutZ = e.car.z; e.offT = 0;
    this.clearStuck(e);
    e.moved = e.progress - was;
    if (e.moved < 0) this.log?.lost(e, 'drop');
  }

  caughtCutting(e, forward = true) {
    e.cuts = (e.cuts || 0) + 1; e.cutWarnT = 0;
    this.log?.lost(e, 'cut');
    const air = e.car.airborne && e.car.spec.glide && this.def.lostInAir; // (flown away, not a short cut)
    if (e.human && (forward || air)) this.hud.flash(this.humanCount?.() > 1 ? `${e.name}: ${air ? air.toLowerCase() : 'no shortcuts!'}` : air || 'No shortcuts!', e.color.hex);
    this.particles.emit(e.car.x, e.car.y + 1, e.car.z, { color: 0xffffff, n: 14, size: 2.2, life: 0.6, spread: 8, up: 4, grav: 0, grow: 2.5, alpha: 0.7 });
    this.respawn(e);
  }

  respawn(e) {
    const c = e.car, tr = this.track;
    let s = e.lastGoodS - 3;
    // find a free spot (not on top of another car)
    let lat = 0;
    for (const tryLat of [0, -3.5, 3.5, -6, 6]) {
      const p = tr.place(s, tryLat);
      if (!this.cars.some((o) => o !== e && !o.out && o.car.state === 'drive' && Math.hypot(o.car.x - p.x, o.car.z - p.z) < 4.5)) { lat = tryLat; break; }
    }
    const p = tr.place(s, lat);
    c.place(p.x, p.z, p.angle);
    c.level = e.lvl = e.lastGoodL ?? 0;
    c.y = c.groundY = this.physics.groundAt(p.x, p.z, c.level).g; // respawning on a viaduct, bridge or platform
    c.ghost = 1.2;
    e.offT = 0; e.respawnT = 0;
    const n = tr.nearest(p.x, p.z, e.trackI, 120, c.level);
    // keep the lap count: pick the lap that puts the car nearest to its progress before the respawn
    const r = this.relS(n.s), L = tr.length;
    e.lap = Math.round((e.progress - r) / L);
    e.progress = e.lap * L + r;
    e.trackI = n.i; e.trackS = n.s; c.trackS = n.s;
    this.clearStuck(e);
    e.cutGain = 0; e.cutX = p.x; e.cutZ = p.z;
    this.skids.break(c.index + 'l'); this.skids.break(c.index + 'r');
    this.particles.emit(p.x, 1, p.z, { color: 0xffffff, n: 10, size: 2, life: 0.5, spread: 6, up: 3, grav: 0, grow: 2.5, alpha: 0.6 });
  }

  // Stuck cars go back on the road: less than STUCK.dist of progress along the track in STUCK.time s (pushing
  // against a wall counts), for every driver during the race (not the countdown, a finished car's cool-down
  // lap or a car that is out). Worlds set e.holdT from tick() while a car waits at a closed crossing or gate:
  // the timer pauses while it is above zero. Humans see a countdown for the last seconds.
  updateStuck(dt) {
    const many = this.humanCount() > 1;
    for (const e of this.cars) {
      if (e.holdT > 0) e.holdT = Math.max(0, e.holdT - dt);
      if (this.state !== 'race' || e.out || e.finished || e.car.state !== 'drive' || e.progress > e.stuckP + STUCK.dist) { this.clearStuck(e); continue; }
      if (e.holdT > 0) continue;
      // a human who isn't pressing anything is waiting, not stuck (no reset loop for an idle player)
      if (e.human && !(Math.abs(e.car.throttle) > 0.1 || e.car.brake > 0.1)) { this.clearStuck(e); continue; }
      e.stuckT += dt;
      if (e.stuckT >= STUCK.time) {
        this.stuckResets++; e.stuckResets = (e.stuckResets || 0) + 1;
        this.log?.lost(e, 'stuck');
        this.particles.emit(e.car.x, e.car.y + 1, e.car.z, { color: 0xffffff, n: 14, size: 2.2, life: 0.6, spread: 8, up: 4, grav: 0, grow: 2.5, alpha: 0.7 });
        this.respawn(e);
      } else if (e.human && e.stuckT >= STUCK.hint) {
        const n = Math.max(1, Math.ceil(STUCK.time - e.stuckT));
        this.hud.status?.('stuck' + e.colorIndex, `${many ? e.name + ': ' : ''}Stuck? Back on track in ${n}…`, e.color.hex);
        e.stuckHint = true;
      }
    }
  }

  clearStuck(e) {
    e.stuckT = 0; e.stuckP = e.progress;
    if (e.stuckHint) { e.stuckHint = false; this.hud.status?.('stuck' + e.colorIndex, null); }
  }

  handleEvent(ev) {
    this.log?.event(ev);
    const S = this.sound;
    const pan = ev.car ? this.panOf(ev.car.x, ev.car.z) : (ev.x != null ? this.panOf(ev.x, ev.z) : 0);
    const onScreen = ev.car ? this.onScreen(ev.car.x, ev.car.y, ev.car.z, 0.2) : true;
    if (!onScreen) return;
    switch (ev.type) {
      case 'hit': S.bump(ev.strength, pan, null, ev.mat); this.sparks(ev.car, ev.strength); this.crashJuice(ev, pan); break;
      case 'bump':
        S.bump(ev.strength * 0.8, pan, ev.other ? (ev.car.spec.carBounce ? 'bounce' : 'car') : null, ev.mat);
        if (ev.obj && this.def.clackOnBump) S.clack(ev.strength, pan, ev.mat);
        if (!ev.obj && ev.strength >= 14) this.sparksAt(ev.x, ev.car.y + 0.8, ev.z, ev.strength);
        this.crashJuice(ev, pan);
        break;
      case 'clack': S.clack(ev.strength, pan, ev.mat); break;
      case 'land': S.land(ev.strength, pan); this.particles.emit(ev.car.x, 0.3, ev.car.z, { color: this.def.dustColor ?? 0xe8e0d0, n: 8, size: 1.4, life: 0.5, spread: 10, up: 2, grav: 4, grow: 1.6, alpha: 0.5 }); break;
      case 'jump': S.jump(); break;
      case 'fall': if (ev.kind === 'hole') S.plop(); else S.fall(); break;
      case 'pocket': case 'drop': S.plop(); break;
      case 'driftLevel': {
        if (this.state === 'attract') break;
        const hum = this.cars.find((x) => x.car === ev.car)?.human;
        S.driftLevel(ev.level, pan, hum ? 1 : 0.35);
        const c = ev.car, cs = Math.cos(c.angle), sn = Math.sin(c.angle);
        this.particles.emit(c.x - cs * 2, c.y + 0.5, c.z - sn * 2, { color: DRIFT_SPARK[ev.level], n: 10, size: 0.55, life: 0.3, spread: 14, up: 6, grav: 30, alpha: 1 });
        if (hum && !this.driftOutHint) { this.driftOutHint = true; this.hud.flash('Steer out of the slide to boost!', '#fff4dc'); }
        break;
      }
      case 'driftBoost': {
        if (this.state === 'attract') break;
        const e = this.cars.find((x) => x.car === ev.car);
        S.turbo(pan, e && e.human ? 1 : 0.35);
        if (e && e.human) this.rumble(e, 0.35 + 0.25 * ev.level, 120 + 80 * ev.level);
        break;
      }
    }
  }

  sparks(car, strength) {
    if (strength < 12) return;
    this.sparksAt(car.x, car.y + 0.8, car.z, strength);
  }
  sparksAt(x, y, z, strength) {
    this.particles.emit(x, y, z, { color: 0xfff2c0, n: Math.min(14, strength / 3 | 0), size: 0.5, life: 0.25, spread: 25, up: 8, grav: 60, alpha: 1 });
  }

  // ---------- head-to-head ----------
  aliveCars() { return this.cars.filter((e) => !e.out); }
  leader(list = this.aliveCars()) {
    let best = null;
    for (const e of list) if (!best || e.progress > best.progress) best = e;
    return best;
  }

  // Timed hazards about to act on the road ahead, for the warning markers: a world's hazardMarks(time, game) list
  // ({x, z, s, k}: position, arc length, k 0.5..1 = about to act .. acting now), or else its aiHazards() list (those
  // busy now, or within HAZ.soon s).
  hazardMarks() {
    const d = this.def, t = this.time;
    if (d.hazardMarks) return d.hazardMarks(t, this) || [];
    const list = d.aiHazards && d.aiHazards();
    const out = this.hazOut || (this.hazOut = []);
    out.length = 0;
    if (!list) return out;
    for (const h of list) {
      const now = h.mark || h.busy(t); // (mark: it is always there, like a hole)
      if (!now && !h.busy(t + HAZ.soon * 0.5) && !h.busy(t + HAZ.soon)) continue;
      const p = this.track.place(h.s, (h.lo + h.hi) / 2);
      out.push({ x: p.x, z: p.z, s: h.s, k: now ? 1 : 0.6 });
    }
    return out;
  }

  // Warning markers at the screen edge for hazards on the road ahead of a human driver (up to HAZ.ahead units) that
  // are off screen: a pulsing "!" pointing at them, brighter while the hazard acts.
  updateHazardMarks() {
    const box = this.hazBox || (this.hazBox = typeof document !== 'undefined' && document.getElementById('hazmarks'));
    if (!box) return;
    const els = this.hazEls || (this.hazEls = []);
    let n = 0;
    if ((this.state === 'race' || this.state === 'roundEnd') && this.world) {
      const humans = this.cars.filter((e) => e.human && !e.out && !e.finished);
      const marks = humans.length ? this.hazardMarks() : [];
      const L = this.track.length, v = this.tmpV;
      for (const m of marks) {
        if (n >= HAZ.max) break;
        let near = Infinity;
        for (const e of humans) near = Math.min(near, (((m.s - e.trackS) % L) + L) % L);
        if (near > HAZ.ahead || this.onScreen(m.x, 0, m.z, -0.05)) continue;
        // one marker for a cluster (the six traps of a trap room): the most urgent within HAZ.merge units
        let dup = false;
        for (let i = 0; i < n; i++) if (Math.hypot(m.x - this.hazShown[i].x, m.z - this.hazShown[i].z) < HAZ.merge) { dup = true; if (m.k >= 1) els[i].classList.add('now'); break; }
        if (dup) continue;
        (this.hazShown || (this.hazShown = []))[n] = m;
        this.R.project(m.x, 0, m.z, v);
        let px = v.x, py = v.y;
        if (v.z > 1) { px = -px; py = -py; } // behind the camera
        const f = Math.max(Math.abs(px) / 0.8, Math.abs(py) / 0.8, 1e-3);
        px /= f; py /= f;
        let el = els[n];
        if (!el) { el = els[n] = document.createElement('div'); el.className = 'hazmark'; el.innerHTML = '<span>!</span>'; box.appendChild(el); }
        el.style.left = `${(px + 1) * 50}%`; el.style.top = `${(1 - py) * 50}%`;
        el.style.setProperty('--a', `${Math.atan2(-py, px)}rad`);
        el.classList.toggle('now', m.k >= 1);
        el.style.opacity = String(0.55 + 0.45 * m.k);
        el.hidden = false;
        n++;
      }
    }
    for (let i = n; i < els.length; i++) els[i].hidden = true;
  }

  onScreen(x, y, z, margin = 0) {
    const p = this.R.project(x, y, z, this.tmpV);
    return p.z < 1 && Math.abs(p.x) <= 1 + margin && Math.abs(p.y) <= 1 + margin;
  }

  checkElimination() {
    const alive = this.aliveCars();
    for (const e of alive) {
      const c = e.car;
      // only judged while driving or falling on screen; a respawned car off screen is out too
      const off = !this.onScreen(c.x, Math.max(0, c.y), c.z, 0.04);
      if (off && c.state !== 'hidden') {
        e.out = true; c.state = 'out';
        this.sound.out();
        this.hud.flash(`${e.name} is out!`, e.color.hex);
      }
    }
    let still = this.aliveCars();
    // every human is out but several CPU cars remain: give the round to the leading CPU after a short moment
    const hasHumans = this.cars.some((e) => e.human);
    if (hasHumans && still.length > 1 && !still.some((e) => e.human)) {
      this.cpuOnlyT = (this.cpuOnlyT || 0) + STEP;
      if (this.cpuOnlyT > 2.2) still = [this.leader(still)];
    } else this.cpuOnlyT = 0;
    if (still.length <= 1) {
      this.cpuOnlyT = 0;
      const w = still[0] || null;
      this.state = 'roundEnd';
      this.roundEndT = 2.6;
      this.roundWinner = w;
      this.log?.round(w);
      if (w) {
        w.points++;
        this.sound.roundWin();
        this.hud.message(`${w.name} wins the round`, 'round', w.color.hex);
      } else {
        this.hud.message('Nobody survived!', 'round');
      }
      const ref = w || this.leader(this.cars);
      this.lastRoundS = ref ? ref.trackS : this.startS;
      this.lastRoundProg = ref ? ref.progress : 0;
    }
  }

  nextRound() {
    const champ = this.cars.find((e) => e.points >= this.pointsToWin);
    if (champ) return this.endMatch(champ);
    this.round++;
    for (const e of this.cars) { e.out = false; e.car.state = 'drive'; }
    // everybody restarts where the round was won, moved on past any stretch the world keeps clear of a grid (a jump
    // over a hole, crossing traffic): def.noGrid(track) gives [s0, s1] arc-length spans
    let s = this.lastRoundS + 4, prog = (this.lastRoundProg ?? 0) + 4;
    const L = this.track.length, spans = this.def.noGrid ? this.def.noGrid(this.track) : [];
    const fwd = (a, b) => ((b - a) % L + L) % L;
    for (let k = 0; k < 4; k++) {
      const hit = spans.find(([a, b]) => fwd(a, s + 2) < fwd(a, b) + 13); // the grid reaches 10.5 back, 2 ahead
      if (!hit) break;
      const d = fwd(s, hit[1] + 11);
      s += d; prog += d;
    }
    this.placeGrid(s, this.roundWinner, prog);
    this.snapCamera();
    this.hud.message('', null);
    this.beginCountdown(false);
  }

  // ---------- race ----------
  checkRace() {
    const humans = this.cars.filter((e) => e.human);
    const done = humans.length ? humans.every((e) => e.finished) : this.cars.every((e) => e.finished);
    // humans that fall too far behind the shared screen get pulled forward
    if (humans.length > 1) {
      for (const e of humans) {
        if (e.finished || e.car.state !== 'drive') continue;
        if (!this.onScreen(e.car.x, e.car.y, e.car.z, 0.02)) {
          const lead = this.leader(humans.filter((h) => !h.finished)) || e;
          this.log?.lost(e, 'behind');
          e.lastGoodS = lead.trackS - 10;
          e.progress = lead.progress - 10; // respawn() keeps the lap count consistent with this
          this.respawn(e);
        }
      }
    }
    const all = this.cars.every((e) => e.finished);
    if (done && !this.raceDoneT && !this.waitT) {
      // every human is home: the others get up to FINISH.wait s to finish too (Enter, A or a tap skips)
      if (all) this.raceDoneT = FINISH.party;
      else { this.waitT = FINISH.wait; this.finishWatch = true; this.hud.message(this.waitText(), 'note'); }
    }
    if (this.waitT) {
      this.waitT -= STEP;
      if (all) { this.waitT = 0; this.hud.message('', null); this.raceDoneT = FINISH.party; }
      else if (this.waitT <= 0) { this.waitT = 0; this.hud.message('', null); this.raceDoneT = STEP / 2; }
    }
    if (this.raceDoneT) {
      this.raceDoneT -= STEP;
      if (this.raceDoneT <= 0) {
        this.raceDoneT = 0;
        // rank the rest by progress, with the distance they still had to go (shown as "+0.3 lap")
        const L = this.track.length;
        const rest = this.cars.filter((e) => !e.finished).sort((a, b) => b.progress - a.progress);
        for (const e of rest) { this.finishOrder.push(e); e.place = this.finishOrder.length; e.gapLaps = Math.max(0, this.laps - e.progress / L); }
        this.endMatch(this.finishOrder[0]);
      }
    }
  }

  waitText() {
    const h = this.cars.filter((e) => e.human).map((e) => e.driver.type);
    const how = h.includes('touch') ? 'Tap' : h.length && h.every((t) => t === 'pad') ? 'Press A' : 'Enter';
    return `Waiting for the others… ${how} to skip`;
  }
  // (not in the first second: a steering correction or brake tap right after the line mustn't end it by accident)
  canSkipWait() { return this.state === 'race' && this.mode === 'race' && this.waitT > 0 && this.waitT < FINISH.wait - 1; }
  // end the wait now: whoever hasn't finished is ranked by distance
  skipWait() {
    if (!(this.waitT > 0)) return;
    this.waitT = 0;
    this.hud.message('', null);
    this.raceDoneT = STEP / 2;
  }

  // Matched drivers: after a race, move this table's pace level towards the player winning by MATCH.aim seconds
  learnPace(standings) {
    const i = standings.findIndex((e) => e.human), me = standings[i];
    if (!me || standings.length < 2) return;
    // seconds ahead of the next car (won) or behind the winner (lost); a car still out on the track counts as far
    const other = standings[i === 0 ? 1 : 0];
    const m = i === 0 ? (other.finished ? other.finishTime - me.finishTime : 8) : -(me.finished ? me.finishTime - other.finishTime : 10);
    const move = clamp((m - MATCH.aim) * MATCH.perSec, -MATCH.maxMove, MATCH.maxMove) - MATCH.place * Math.max(0, i - 1);
    this.paceLevel = clamp(this.paceLevel + move, MATCH.min, MATCH.max);
    savePace(this.def.id, this.paceLevel, move * MATCH.share, MATCH.min, MATCH.max);
  }

  endMatch(winner) {
    this.state = 'matchEnd';
    this.sound.silenceEngines();
    this.sound.raceEnd();
    this.sound.matchWin();
    const standings = this.mode === 'h2h'
      ? [...this.cars].sort((a, b) => b.points - a.points)
      : [...this.finishOrder];
    this.hud.message('', null);
    if (this.matched) this.learnPace(standings);
    // career stars for the one human driver of a race against at least two rivals
    if (this.mode === 'race' && standings.length >= 3 && standings.filter((e) => e.human).length === 1) {
      const i = standings.findIndex((e) => e.human), n = Math.max(0, 3 - i);
      this.stars = awardStars(this.def.id, this.pro ? n : this.skillSetting === 'easy' ? Math.min(n, 1) : n, this.pro);
    }
    if (this.onMatchEnd) this.onMatchEnd({ winner, standings, mode: this.mode });
  }

  // ---------- time trial ----------
  trackSig() { return Math.round(this.track.length * 10) + ':' + this.startS; }

  setupTimeTrial() {
    const id = this.def.id;
    let rec = loadBest(id);
    // the track changed since the record was set: its ghost would drive through the scenery
    if (rec && rec.sig !== this.trackSig()) { clearBest(id); rec = null; }
    this.tt = {
      best: rec ? rec.t : null, ghost: rec ? decodeGhost(rec.g) : null,
      lastLap: null, laps: 0, rec: [], recAcc: 0, recording: false, newBest: 0,
    };
    this.buildGhostModel(this.cars[0].colorIndex);
  }

  sampleGhost(e) { const c = e.car; this.tt.rec.push(c.x, c.y, c.z, c.angle); }

  recordGhost(dt) {
    const T = this.tt;
    if (!T.recording || this.state !== 'race') return;
    T.recAcc += dt;
    if (T.recAcc >= 1 / GHOST_HZ - 1e-9) { T.recAcc -= 1 / GHOST_HZ; this.sampleGhost(this.cars[0]); }
    if (T.rec.length > 4 * GHOST_HZ * 300) T.recording = false; // a five-minute lap isn't going to be a record
  }

  onTimeTrialLap(e) {
    const T = this.tt, now = this.raceTime;
    if (e.lap >= 1 && T.recording && e.midSeen) {
      const lapTime = now - e.lapStart;
      T.lastLap = lapTime; T.laps++;
      this.log?.lap(e, lapTime);
      const prev = T.best;
      if (prev == null || lapTime < prev) {
        T.best = lapTime;
        this.sampleGhost(e); // final sample at the line
        const g = encodeGhost(T.rec);
        saveBest(this.def.id, { t: lapTime, sig: this.trackSig(), veh: this.def.vehicle, hz: GHOST_HZ, g, date: Date.now() });
        T.ghost = decodeGhost(g); // race the stored (quantised) version from now on
        T.newBest = this.time;
        this.hud.flash(`New best lap! ${formatTime(lapTime)}`, '#ffc93c');
        this.sound.newBest();
      } else {
        this.hud.flash(`${formatTime(lapTime)}  +${(lapTime - prev).toFixed(2)}`, '#fff4dc');
      }
    }
    // next lap: restart the clock, the recording and the ghost
    e.lapStart = now; e.midSeen = false;
    T.rec = []; T.recAcc = 0; T.recording = true;
    this.sampleGhost(e);
  }

  buildGhostModel(colorIndex) {
    this.removeGhostModel();
    const vtype = this.def.vehicle || 'sports';
    const model = buildCar(vtype, PLAYER_COLORS[colorIndex], colorIndex + 1);
    // the car's own look, see-through: translucent clones of its materials (the real cars keep theirs)
    const clones = new Map();
    model.root.traverse((o) => {
      if (!o.isMesh) return;
      let m = clones.get(o.material);
      if (!m) {
        m = o.material.clone();
        m.transparent = true; m.opacity = GHOST_OPACITY; m.depthWrite = true;
        if (m.emissive) { m.emissive.set(0x9fd0ff); m.emissiveIntensity = 0.18; }
        clones.set(o.material, m);
      }
      o.material = m; o.castShadow = false; o.receiveShadow = false; o.renderOrder = 4;
    });
    model.root.visible = false;
    this.R.scene.add(model.root);
    this.ghostModel = model; this.ghostMats = [...clones.values()]; this.ghostSpin = 0;
  }

  removeGhostModel() {
    const m = this.ghostModel;
    if (!m) return;
    this.R.scene.remove(m.root);
    // the translucent clones are its materials now (the originals were swapped out): disposeCar frees them
    // together with the geometries and the number decal
    disposeCar(m);
    this.ghostModel = null; this.ghostMats = [];
  }

  // The ghost replays the best lap from the moment the current lap started.
  ghostPose() {
    const T = this.tt, G = T && T.ghost;
    if (!G || !T.recording || (this.state !== 'race' && this.state !== 'paused')) return null;
    const t = this.raceTime - this.cars[0].lapStart;
    const n = G.length / 4, f = t * GHOST_HZ;
    if (f < 0 || f >= n - 1) return null; // the ghost has finished its lap
    const i = Math.floor(f), k = f - i, a = i * 4, b = a + 4;
    return {
      x: G[a] + (G[b] - G[a]) * k, y: G[a + 1] + (G[b + 1] - G[a + 1]) * k, z: G[a + 2] + (G[b + 2] - G[a + 2]) * k,
      angle: G[a + 3] + (G[b + 3] - G[a + 3]) * k, speed: Math.hypot(G[b] - G[a], G[b + 2] - G[a + 2]) * GHOST_HZ,
    };
  }

  updateGhost(dt) {
    const m = this.ghostModel;
    if (!m) return;
    const p = this.ghostPose();
    if (!p) { m.root.visible = false; return; }
    m.root.visible = true;
    m.root.position.set(p.x, p.y, p.z);
    m.root.rotation.y = -p.angle;
    this.ghostSpin += p.speed * dt / 0.55;
    for (const wh of m.wheels) wh.spinner.rotation.z = -this.ghostSpin * (0.5 / wh.r);
    // fade out when the player drives right through it
    const c = this.cars[0].car;
    const d = Math.hypot(c.x - p.x, c.z - p.z);
    const op = GHOST_OPACITY * clamp((d - 1.5) / 4, 0.4, 1);
    for (const mat of this.ghostMats) mat.opacity = op;
  }

  // ---------- camera ----------
  cameraFocus() {
    if (this.camOverride) return this.camOverride;
    const tr = this.track;
    // held upright (portrait), fit a narrower stretch across the screen so the cars stay about as big as in
    // landscape; the taller view shows more of the track ahead instead
    const asp = this.R.camera.aspect, fit = asp < 1 ? Math.pow(asp, 0.75) : 1;
    const baseW = (asp < 1 ? 70 : 88) * fit;
    if (this.mode === 'h2h' || this.state === 'attract') {
      const L = this.leader() || this.cars[0];
      if (!L) return { x: tr.x[0], z: tr.z[0], w: baseW };
      const c = L.car;
      const ahead = tr.at(L.trackS + 13);
      // look toward where the leader is heading on the track
      let x = c.x * 0.55 + ahead.x * 0.45, z = c.z * 0.55 + ahead.z * 0.45;
      let w = baseW;
      // after a long round the view slowly closes in to force a result
      if (this.state === 'race' && this.roundTime > 40) w = baseW - Math.min(32, (this.roundTime - 40) * 1.1) * fit;
      return { x, z, w };
    }
    // race / time trial: frame the human drivers (once they are all home: the cars still coming up to the line)
    const humans = this.cars.filter((e) => e.human && !e.finished);
    const list = this.finishWatch ? this.finishWatchList() : humans.length ? humans : this.cars.filter((e) => e.human);
    const focus = list.length ? list : [this.leader(this.cars)];
    if (!focus[0]) return { x: tr.x[0], z: tr.z[0], w: baseW }; // (the next table of a cup is still loading: no cars yet)
    if (focus.length === 1 && focus[0] && focus[0].human && !this.finishWatch && !this.noSoloCam) return this.soloFocus(focus[0], baseW, asp);
    let minX = Infinity, maxX = -Infinity, minZ = Infinity, maxZ = -Infinity, sx = 0, sz = 0;
    for (const e of focus) {
      const a = tr.at(e.trackS + 10);
      const fx = e.car.x * 0.6 + a.x * 0.4, fz = e.car.z * 0.6 + a.z * 0.4;
      minX = Math.min(minX, fx); maxX = Math.max(maxX, fx); minZ = Math.min(minZ, fz); maxZ = Math.max(maxZ, fz);
      sx += fx; sz += fz;
    }
    if (this.finishWatch && focus[0] && !focus[0].finished && this.laps * tr.length - focus[0].progress < 45) {
      // the next car is close to the line: keep the line in view too
      const p = tr.at(this.startS);
      minX = Math.min(minX, p.x); maxX = Math.max(maxX, p.x); minZ = Math.min(minZ, p.z); maxZ = Math.max(maxZ, p.z);
    }
    const spread = Math.max(maxX - minX, (maxZ - minZ) * this.R.camera.aspect);
    // one car followed: its sideways speed, for the camera's lead on a phone held upright (updateCamera)
    const vx = focus.length === 1 && focus[0] ? focus[0].car.vx : 0;
    return { x: (minX + maxX) / 2, z: (minZ + maxZ) / 2, w: clamp(spread * 1.25 + 20, baseW * 0.9, 150), vx };
  }

  // One human driver (race, championship, time trial): the view belongs to that car, so it looks down the road.
  // The car and two points on the road ahead of it (about a second away at its speed) are kept inside the middle
  // of the screen: the car sits towards the edge it is coming from, and the view widens when the road ahead runs
  // across the short side of the screen (sideways on a phone held upright, up or down when it is held flat).
  soloFocus(e, baseW, asp) {
    const tr = this.track, c = e.car, S = SOLO_CAM;
    const look = clamp(Math.hypot(c.vx, c.vz) * S.secs, S.min, S.max) * (this.def.camLook || 1); // (camLook: a table may look less far)
    let minX = c.x, maxX = c.x, minZ = c.z, maxZ = c.z;
    for (const k of [0.5, 1]) {
      const a = tr.at(e.trackS + look * k);
      minX = Math.min(minX, a.x); maxX = Math.max(maxX, a.x); minZ = Math.min(minZ, a.z); maxZ = Math.max(maxZ, a.z);
    }
    // ground shown from top to bottom of the screen, per unit of width
    const depth = 1 / (asp * Math.sin(this.R.elevation || 1.08));
    const need = Math.max((maxX - minX) / S.inner, (maxZ - minZ) / (S.inner * depth));
    return { x: (minX + maxX) / 2, z: (minZ + maxZ) / 2, w: clamp(need, baseW, baseW * (asp < 1 ? S.widenUp : S.widen)), vx: 0, solo: c };
  }

  // the unfinished cars nearest the line (the next to arrive and any close behind it), or the last finisher
  finishWatchList() {
    const left = this.cars.filter((e) => !e.finished && !e.out).sort((a, b) => b.progress - a.progress);
    if (!left.length) return this.finishOrder.length ? [this.finishOrder[this.finishOrder.length - 1]] : [];
    return left.filter((e) => left[0].progress - e.progress < 40);
  }

  updateCamera(dt) {
    const f = this.cameraFocus();
    const rate = this.camOverride ? 1000 : this.state === 'countdown' ? 6 : 3.2;
    // Held upright the view is narrow from side to side, and the trailing camera (about 11 units behind at full
    // speed) let the car run up to the screen edge. There it leads along the direction of travel instead (sideways
    // only, races and time trials; head-to-head keeps its framing, which decides who drops out).
    const upright = clamp((1 - this.R.camera.aspect) / 0.45, 0, 1);
    this.camLead = damp(this.camLead, (f.vx || 0) * CAM_LEAD * upright, 4, dt);
    // a camera that eases towards a moving point trails it by speed / rate: the solo view adds most of that back,
    // so the car really sits where soloFocus frames it
    const ff = f.solo && this.state !== 'countdown' ? SOLO_CAM.trail / rate : 0;
    this.camX = damp(this.camX, f.x + this.camLead + (ff ? f.solo.vx * ff : 0), rate, dt);
    this.camZ = damp(this.camZ, f.z + (ff ? f.solo.vz * ff : 0), rate, dt);
    this.camW = damp(this.camW, f.w, 2, dt);
    this.camY = this.def.camLift ? damp(this.camY || 0, this.camHeight(), 2.4, dt) : 0;
    this.R.placeCamera(this.camX, this.camZ, this.camW, this.camY);
  }

  // ---------- visuals & audio ----------
  updateVisuals(dt) {
    // pushable objects: rolling balls and sliding cubes
    for (const d of this.physics.dynamics) {
      const m = d.mesh;
      if (!m) continue;
      m.visible = d.state !== 'sunk';
      if (d.pop) { d.pop = Math.max(0, d.pop - dt * 3); m.scale.setScalar(1 - d.pop * 0.9); } else if (m.scale.x !== 1 && !d.keepScale) m.scale.setScalar(1);
      m.position.set(d.x, (d.baseY ?? d.r) + (d.y || 0), d.z);
      const sp = Math.hypot(d.vx, d.vz);
      if (sp > 0.01) {
        if (d.slide) m.rotation.y += (d.spin ?? 0.08) * sp * dt * (d.spinDir || (d.spinDir = Math.random() < 0.5 ? -1 : 1));
        else {
          // roll around the axis perpendicular to motion
          const ang = (sp * dt) / d.r;
          this._axis = this._axis || new THREE.Vector3();
          this._q = this._q || new THREE.Quaternion();
          this._axis.set(d.vz / sp, 0, -d.vx / sp);
          this._q.setFromAxisAngle(this._axis, ang);
          m.quaternion.premultiply(this._q);
        }
      }
    }
    this.updateGhost(dt);
    this.wet?.update(dt);
    for (const e of this.cars) {
      const c = e.car, m = e.model;
      if (c.bog > 0 && c.state === 'drive') c.wheelSpin += dt * 70; // wheels spinning on the spot
      syncCar(m, c, this.time);
      // ghost blink after respawn
      if (c.ghost > 0 && c.state === 'drive') showCar(m, Math.floor(this.time * 14) % 2 === 0);
      if (this.wet) this.wadeThrough(c, dt, e.human);
      if (c.state !== 'drive' || c.airborne) { this.skids.break(c.index + 'l'); this.skids.break(c.index + 'r'); continue; }
      const sp = c.speed;
      const cs = Math.cos(c.angle), sn = Math.sin(c.angle);
      // drift sparks from the rear wheels once the slide has charged (blue, then orange)
      if (c.drift && c.drift.level > 0) {
        for (let n = Math.floor(dt * 110 + Math.random()); n > 0; n--) {
          const side = Math.random() < 0.5 ? -1 : 1, wz = c.spec.wid * 0.47;
          const bx = c.x - cs * c.spec.axle * 1.2 - sn * wz * side, bz = c.z - sn * c.spec.axle * 1.2 + cs * wz * side;
          this.particles.emit(bx, c.y + 0.35, bz, { color: DRIFT_SPARK[c.drift.level], n: 2, size: 0.75, life: 0.28, spread: 10, up: 5, grav: 35, alpha: 1, vx: -c.vx * 0.2, vz: -c.vz * 0.2 });
        }
      }
      // turbo start: flames and puffs from the exhaust
      if (c.turbo > 0) this.exhaust(c, 0.6 + 0.4 * Math.min(1, c.turbo / 0.5), Math.max(1, Math.round(dt * 45)));
      // slipstream: faint wind streaks streaming past the car
      if (c.draft > 0.3 && sp > 18 && Math.random() < dt * 30 * c.draft) {
        const side = Math.random() < 0.5 ? -1 : 1;
        const along = c.spec.len * (0.2 + Math.random() * 0.5), out = c.spec.wid * (0.6 + Math.random() * 0.4);
        const px = c.x + cs * along - sn * out * side, pz = c.z + sn * along + cs * out * side, py = c.y + 0.4 + Math.random() * 1.0;
        // a short dotted line along the car that streams backwards past it
        for (let k = 0; k < 6; k++) {
          this.particles.emit(px - cs * k * 0.3, py, pz - sn * k * 0.3, { color: 0xcfe0f2, size: 0.3 - k * 0.025, life: 0.22, spread: 0.15, up: 0, grav: 0, grow: 1, alpha: 0.8 * c.draft, vx: c.vx * 0.6, vz: c.vz * 0.6 });
        }
      }
      if (c.spec.boat) {
        // boats: foam wake from the stern, spray from the bow in hard turns, no skid marks
        const sx = c.x - cs * 2.4, sz = c.z - sn * 2.4;
        const wake = this.def.wake || { color: 0xf4fbff };
        if (sp > 6 && Math.random() < dt * (6 + sp * 0.9)) {
          this.particles.emit(sx, 0.15, sz, { color: wake.color, size: 1.1 + sp * 0.02, life: 0.9, spread: 2.2, up: 0.4, grav: 0, grow: 3.2, alpha: 0.55, vx: -c.vx * 0.1, vz: -c.vz * 0.1 });
        }
        if (c.slip > 10 && sp > 15 && Math.random() < dt * 30) {
          const side = Math.sign(-c.vx * sn + c.vz * cs) || 1;
          this.particles.emit(c.x + cs * 1.2 + sn * side, 0.5, c.z + sn * 1.2 - cs * side, { color: wake.color, size: 0.6, life: 0.45, spread: 6, up: 9, grav: 40, grow: 1.2, alpha: 0.85 });
        }
        continue;
      }
      if (c.spec.hover) {
        // hovercraft: a ring of spray/dust blown out from under the skirt, no skid marks
        const surf = this.def.dust?.[c.surface] || this.def.dust?.normal;
        const col = c.surface === 'water' ? (this.def.wake?.color ?? 0xf4fbff) : (surf?.color ?? this.def.hoverSpray ?? 0xe8e4dc);
        if (Math.random() < dt * (5 + sp * 0.6)) {
          const a = Math.random() * Math.PI * 2;
          this.particles.emit(c.x + Math.cos(a) * 2.2, 0.2, c.z + Math.sin(a) * 1.5, { color: col, size: 0.9, life: 0.5, spread: 3, up: 1.2, grav: 2, grow: 2.4, alpha: 0.4, vx: Math.cos(a) * 6 - c.vx * 0.2, vz: Math.sin(a) * 6 - c.vz * 0.2 });
        }
        continue;
      }
      // skid marks from the rear wheels when sliding or braking hard
      const skid = clamp((c.slip - 8) / 20, 0, 1) + (c.brake > 0.5 && sp > 20 ? 0.35 : 0) + (c.surface === 'slick' ? 0.1 : 0);
      const bx = c.x - cs * c.spec.axle * 1.1, bz = c.z - sn * c.spec.axle * 1.1;
      const wz = c.spec.wid * 0.45;
      if (skid > 0.05 && c.surface !== 'water') {
        this.skids.add(c.index + 'l', bx - sn * wz, c.y, bz + cs * wz, 0.45, skid);
        this.skids.add(c.index + 'r', bx + sn * wz, c.y, bz - cs * wz, 0.45, skid);
      } else { this.skids.break(c.index + 'l'); this.skids.break(c.index + 'r'); }
      // surface particles
      const dust = this.def.dust?.[c.liquid] ?? this.def.dust?.[c.surface] ?? (c.surface === 'normal' ? this.def.dust?.normal : null);
      if (dust && sp > 12 && Math.random() < dt * (sp / 6) * (dust.rate ?? 1)) {
        this.particles.emit(bx, 0.4, bz, { color: dust.color, size: dust.size ?? 1.2, life: dust.life ?? 0.6, spread: 4, up: dust.up ?? 2, grav: dust.grav ?? 3, grow: dust.grow ?? 1.8, alpha: dust.alpha ?? 0.5, vx: -c.vx * 0.15, vz: -c.vz * 0.15 });
      }
      if ((skid > 0.4 || c.bog > 0) && Math.random() < dt * (c.bog > 0 ? 40 : 20) && this.def.smoke !== false) {
        this.particles.emit(bx, 0.4, bz, { color: 0xdddddd, size: 1.4, life: 0.5, spread: 3, up: 1.5, grav: -1, grow: 2.2, alpha: 0.28 });
      }
    }
    for (const p of this.kit.liquids || []) p.update(dt);
  }

  // Jam, honey, milk: wheels stir the puddle and carry some of it out. Looks and sound only, the driving is in physics.js.
  // c.liquid: name of the liquid the car's middle is in, or null.
  wadeThrough(c, dt, human) {
    const down = c.state === 'drive' && !c.airborne, was = c.liquid ?? null, P = this.physics;
    c.liquid = down ? P.liquidAt(c.x, c.z) : null;
    if (c.liquid !== was && down && this.onScreen(c.x, c.y, c.z, 0.2)) this.sound.liquid(c.liquid || was, c.liquid ? 'in' : 'out', c.speed, this.panOf(c.x, c.z), human);
    const at = (c.wheelsAt ||= [null, null, null, null]);
    if (!down || c.spec.hover || c.spec.boat) { for (let i = 0; i < 4; i++) { at[i] = null; this.wet.lift(c.index * 4 + i); } return; }
    const cs = Math.cos(c.angle), sn = Math.sin(c.angle), ax = c.spec.axle * 1.1, wz = c.spec.wid * 0.42;
    for (let i = 0; i < 4; i++) {
      const f = i < 2 ? -ax : ax, q = i % 2 ? wz : -wz, x = c.x + cs * f - sn * q, z = c.z + sn * f + cs * q, liquid = P.liquidAt(x, z), old = at[i];
      if (liquid && old) for (const p of this.kit.liquids || []) if (p.kind === liquid) p.wheel(old.x, old.z, x, z, dt);
      if (i < 2) this.wet.roll(c.index * 4 + i, x, c.y + (this.kit.clothY?.(x, z) ?? 0) + 0.045, z, liquid ? this.def.wetColors?.[liquid] ?? 0xffffff : null);
      if (old) { old.x = x; old.z = z; } else at[i] = { x, z };
    }
  }

  panOf(x, z) {
    const p = this.R.project(x, 0, z, this.tmpV);
    return clamp(p.x, -1, 1);
  }

  updateAudio() {
    const S = this.sound;
    if (!S.ctx) return;
    S.frame(this);
    this.cars.forEach((e, i) => {
      const c = e.car;
      const vis = !e.out && c.state === 'drive';
      const vol0 = vis ? (e.human ? 1 : 0.55) * (this.onScreen(c.x, c.y, c.z, 0.3) ? 1 : 0.3) : 0;
      // a car riding along the edge of the view flicks on and off screen: ease its level (0.25 s), don't pump it
      const now = this.time, dtA = Math.min(0.1, Math.max(0, now - (e.volT ?? now)));
      e.volT = now;
      const vol = e.volS = !vis || e.volS == null ? vol0 : e.volS + (vol0 - e.volS) * (1 - Math.exp(-dtA / 0.25));
      // countdown revs: keyboard gas, or for auto-gas drivers (touch, Easy keys) the turbo-start press
      let rev = c.throttle;
      if (this.state === 'countdown') {
        if (!e.human) rev = 0.3;
        else { const ctl = this.input.read(e.driver); rev = autoGas(e.driver) ? (ctl.launch ? 1 : 0.2) : ctl.throttle; }
      }
      // a bogged launch screams at high revs with little speed
      const spd = c.bog > 0 ? Math.max(0.75, Math.abs(c.fwdSpeed) / c.spec.maxSpeed) : Math.abs(c.fwdSpeed) / c.spec.maxSpeed;
      S.updateEngine(i, Math.min(1.1, spd), rev, c.airborne ? 0 : c.slip, this.panOf(c.x, c.z), vol);
      S.updateLiquid(i, vis && !c.airborne && c.bog <= 0 ? c.liquid : null, c.speed, this.panOf(c.x, c.z), vol / (e.human ? 1 : 0.55), e.human);
    });
  }

  pause(on) {
    if (on && (this.state === 'race' || this.state === 'countdown' || this.state === 'roundEnd')) {
      this.prevState = this.state; this.state = 'paused'; this.sound.setPaused(true);
      return true;
    }
    if (!on && this.state === 'paused') { this.state = this.prevState; this.acc = 0; this.sound.setPaused(false); return true; }
    return false;
  }

  // Attract mode: CPU cars racing behind the menu.
  startAttract() {
    this.startMatch({ drivers: [0, 1, 2, 3].map((i) => ({ type: 'cpu', color: i })), mode: 'h2h', pointsToWin: 99, skill: 'hard', catchup: 'off' });
    this.state = 'attract';
    this.sound.stopEngines(); // no engine voices running behind the menus, and no bumps
    this.sound.behindMenu = true;
    this.hud.message('', null);
    if (this.collect) this.collect.show();
  }
}

function racingOrHeld(state) { return state === 'race' || state === 'roundEnd' || state === 'attract' || state === 'countdown'; }

export function ordinal(n) {
  const s = ['th', 'st', 'nd', 'rd'], v = n % 100;
  return n + (s[(v - 20) % 10] || s[v] || s[0]);
}

// Dark worlds (`headlights: true` or {intensity, distance, angle, color}): each car lights the road ahead.
function addHeadlights(model, cfg) {
  const o = cfg === true ? {} : cfg;
  const L = new THREE.SpotLight(o.color ?? 0xfff1d6, o.intensity ?? 40, o.distance ?? 48, o.angle ?? 0.6, o.penumbra ?? 0.55, o.decay ?? 1.2);
  L.position.set(1.9, 1.3, 0);
  L.target.position.set(16, -1.5, 0);
  L.castShadow = false;
  model.tilt.add(L); model.tilt.add(L.target);
  model.headlight = L; model.headlightOn = L.intensity; // cars.js showCar() switches it off rather than hiding it
}
