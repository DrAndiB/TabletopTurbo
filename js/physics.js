// Arcade car physics on a flat tabletop with ramps, hazards, pushable objects and drops.
import { clamp, wrapAngle, pointInPoly, segDist } from './util.js';

export const GRAVITY = 120;
export const LAUNCH = 2.4; // exaggerated toy-car jumps

export const VEHICLES = {
  sports: { maxSpeed: 47, accel: 64, brake: 120, reverseMax: 17, turnRate: 3.35, latGrip: 150, drag: 0.22, rolling: 6, len: 4.4, wid: 2.2, r: 1.12, axle: 1.08, mass: 1 },
  formula: { maxSpeed: 51, accel: 70, brake: 135, reverseMax: 17, turnRate: 3.25, latGrip: 170, drag: 0.22, rolling: 6, len: 4.6, wid: 2.1, r: 1.05, axle: 1.2, mass: 0.95 },
  truck: { maxSpeed: 43, accel: 60, brake: 110, reverseMax: 18, turnRate: 3.2, latGrip: 135, drag: 0.2, rolling: 5, len: 4.4, wid: 2.6, r: 1.3, axle: 1.0, mass: 1.25, offroadGrip: 1.0 },
  rover: { maxSpeed: 44, accel: 60, brake: 120, reverseMax: 17, turnRate: 3.35, latGrip: 150, drag: 0.22, rolling: 6, len: 4.4, wid: 2.5, r: 1.22, axle: 1.1, mass: 1.2, offroadGrip: 1.0 },
  // toy speedboat: drifts through turns, coasts to a stop quickly, floats (see spec.boat in game/cars)
  boat: { maxSpeed: 45, accel: 58, brake: 95, reverseMax: 14, turnRate: 3.1, latGrip: 62, drag: 0.5, rolling: 14, len: 4.6, wid: 2.1, r: 1.12, axle: 1.15, mass: 1.0, boat: true, yawFollow: 0.45 },
  // bumper car (fairground): nimble and quick off the line, a little slower on top; bounces off other cars
  // (carBounce: car-car restitution, default CRASH.carE) and a bit off walls (wallBounce: added restitution)
  bumper: { maxSpeed: 40.5, accel: 76, brake: 125, reverseMax: 18, turnRate: 3.55, latGrip: 150, drag: 0.24, rolling: 7, len: 4.0, wid: 2.6, r: 1.2, axle: 0.9, mass: 1.1, carBounce: 1.0, wallBounce: 0.15 },
  // hovercraft: glides over water, sand and land alike, slides through every turn
  hover: { maxSpeed: 45, accel: 56, brake: 70, reverseMax: 14, turnRate: 3.2, latGrip: 50, drag: 0.3, rolling: 4, len: 4.3, wid: 2.4, r: 1.2, axle: 1.05, mass: 0.9, yawFollow: 0.55, hover: true },
  // snowmobile: skis and a track; sure-footed in snow, a little loose
  snowmobile: { maxSpeed: 46, accel: 62, brake: 100, reverseMax: 15, turnRate: 3.3, latGrip: 105, drag: 0.24, rolling: 6, len: 4.3, wid: 2.0, r: 1.08, axle: 1.1, mass: 0.95, offroadGrip: 1.0, yawFollow: 0.8 },
  // monster truck: heavy, rides over low obstacles (clearance) and climbs small steps (stepUp)
  monster: { maxSpeed: 44, accel: 60, brake: 110, reverseMax: 17, turnRate: 3.1, latGrip: 135, drag: 0.2, rolling: 5, len: 4.6, wid: 3.0, r: 1.45, axle: 1.05, mass: 1.5, offroadGrip: 1.0, clearance: 1.7, stepUp: 1.8 },
  // luxury SUV: heavy and planted
  suv: { maxSpeed: 46, accel: 60, brake: 115, reverseMax: 17, turnRate: 3.2, latGrip: 140, drag: 0.22, rolling: 6, len: 4.6, wid: 2.3, r: 1.2, axle: 1.15, mass: 1.3 },
  // drift car (Drift Cup): a wide rear-drive coupe; a brake tap while steering kicks it into a slide (drift: true)
  drifter: { maxSpeed: 47, accel: 66, brake: 115, reverseMax: 17, turnRate: 3.35, latGrip: 140, drag: 0.22, rolling: 6, len: 4.4, wid: 2.3, r: 1.14, axle: 1.08, mass: 1.0, drift: true },
  // bobsleigh (Gudde Rutsch!, Silvester Cup): a drift car on runners: long, narrow and quick, at home on ice
  bob: { maxSpeed: 48, accel: 64, brake: 105, reverseMax: 14, turnRate: 3.35, latGrip: 134, drag: 0.22, rolling: 5, len: 4.7, wid: 1.9, r: 1.1, axle: 1.15, mass: 1.0, offroadGrip: 1.0, drift: true },
  // dune buggy: light and rear-engined, quick off the line, sure-footed in sand, a little loose on the road
  buggy: { maxSpeed: 46, accel: 68, brake: 115, reverseMax: 17, turnRate: 3.4, latGrip: 132, drag: 0.22, rolling: 5, len: 4.2, wid: 2.4, r: 1.16, axle: 1.02, mass: 0.95, offroadGrip: 1.0 },
  // --- Topsy-Turvy Cup ---
  // ride-on mower: sturdy and planted, at home in long grass (which slows it: PhysicsWorld.paceAt)
  mower: { maxSpeed: 47, accel: 62, brake: 110, reverseMax: 15, turnRate: 3.35, latGrip: 140, drag: 0.2, rolling: 7, len: 4.4, wid: 2.7, r: 1.28, axle: 1.02, mass: 1.25, offroadGrip: 1.0 },
  // horseshoe magnet on wheels: strong pull, clings to its line
  magnet: { maxSpeed: 47, accel: 74, brake: 130, reverseMax: 18, turnRate: 3.45, latGrip: 155, drag: 0.22, rolling: 6, len: 4.2, wid: 2.6, r: 1.25, axle: 1.0, mass: 1.15 },
  // rubber duck with wheels: light and a little loose; the world file gives it paddles in the water and wings in the air
  duck: { maxSpeed: 46, accel: 64, brake: 110, reverseMax: 16, turnRate: 3.4, latGrip: 128, drag: 0.22, rolling: 6, len: 4.2, wid: 2.4, r: 1.2, axle: 1.0, mass: 0.9 },
  // clockwork mouse: light, quick off the line, turns on the spot
  mouse: { maxSpeed: 46, accel: 78, brake: 120, reverseMax: 17, turnRate: 3.75, latGrip: 150, drag: 0.22, rolling: 7, len: 4.3, wid: 2.1, r: 1.1, axle: 1.05, mass: 0.85 },
  rally: { maxSpeed: 46, accel: 66, brake: 120, reverseMax: 17, turnRate: 3.4, latGrip: 140, drag: 0.22, rolling: 6, len: 4.3, wid: 2.25, r: 1.14, axle: 1.05, mass: 1.05 },
};

const SURFACES = {
  normal: { grip: 1, drag: 0, accel: 1, top: 1 },
  slick: { grip: 0.08, drag: 0, accel: 0.45, top: 1, spin: 1 },
  sticky: { grip: 1.3, drag: 3.2, accel: 0.75, top: 0.45 },
  slow: { grip: 0.85, drag: 1.6, accel: 0.8, top: 0.62 },
  rough: { grip: 0.9, drag: 0.8, accel: 0.9, top: 0.8 },
  water: { grip: 0.35, drag: 1.4, accel: 0.7, top: 0.7, spin: 0.4 },
};

// Crashes: a hard knock briefly breaks the tyres loose (less lateral grip, slower yaw control), so a
// T-bone shoves a car sideways and spins it, and a nudge in a corner can push the car ahead wide.
// Light rubbing in a pack (velocity change below dv0) stays clean.
export const CRASH = {
  dv0: 3.5,      // velocity change (units/s) below which a hit doesn't stun
  dv1: 27,       // velocity change for the full stun
  maxStun: 0.5,  // seconds of loose grip at full stun (divided by sqrt(mass): heavy cars shrug more off)
  fade: 0.2,     // the last 0.2 s of a stun fade back to full grip
  grip: 0.78,    // share of lateral grip lost at full stun
  yaw: 0.85,     // share of yaw-follow (steering authority) lost at full stun
  longW: 0.6,    // a push along the car's heading counts less than a sideways one
  carE: 0.5,     // car-car restitution
  carSpin: 0.09, // spin from off-centre car-car hits (was 0.06, but grip used to cancel it at once)
  wallSpin: 0.07, // spin from off-centre wall hits
  wallKick: 0.025, // extra twist on hard, square wall hits (capped at 1.5 rad/s)
  corner: 1.0,   // a car already turning hard is up to twice as easy to knock loose
  wallStun: 0.7, // walls stun a bit less than cars (scraping along them is common)
  objStun: 0.5,  // pushable objects soak up much of the hit
  objSpin: 0.07,
};

// Drift cars (spec.drift, the Drift Cup): at speed, a brake tap while steering kicks the tail out into a slide.
// While sliding, the path turns at a share of the grip turn rate (wide with the steering centred, tight with it
// held into the slide) and the body runs at a slip angle to it. Steering the other way (or a crash, or running
// out of speed) ends the slide; a slide held long enough charges sparks (blue, then orange) that fire a boost
// when it ends by steering out. The brake is ignored for a moment after the tap (that was the kick).
export const DRIFT = {
  minSpeed: 18,          // units/s to start a slide
  minSteer: 0.35,        // steering needed with the tap
  tap: 0.35,             // seconds after the tap in which the brake doesn't slow the car
  turn: [0.62, 0.8],     // path turn rate (share of the grip turn rate): steering centred, + held fully into the slide
  angle: [0.3, 0.16],    // slip angle (rad): steering centred, + held fully into the slide
  chase: 9,              // how fast the body swings to its slip angle (1/s)
  scrub: 0.1,            // share of speed lost per second while sliding
  accel: 0.8,            // engine pull while sliding (share)
  top: 0.95,             // top speed while sliding (share)
  out: -0.3,             // steering (into the slide = +1) below this counts as steering out
  release: 0.12,         // seconds of steering out that end the slide (with the boost)
  fizzle: 1.4,           // seconds with the steering centred after which the slide ends by itself (boost too)
  stunEnd: 0.08,         // a crash stun above this ends the slide without a boost
  minEnd: 13,            // below this speed the slide ends without a boost
  levels: [0.6, 1.5],    // seconds of real sliding for the blue, then the orange sparks
  boost: [0.55, 1.05],   // turbo seconds at each level when the slide ends
};

const MOVER_JUMP = 5; // units in one physics step: further than anything on a table really moves
const DM = [0, 0]; // driftMove's result (reused: no allocation per physics step)

// Knock a car loose after a velocity change (dvx, dvz). Returns the stun applied (seconds).
export function stunCar(car, dvx, dvz, scale = 1) {
  const c = Math.cos(car.angle), s = Math.sin(car.angle);
  const along = dvx * c + dvz * s, side = -dvx * s + dvz * c;
  // a car leaning on its tyres in a corner is easier to knock loose (and a shove from behind counts fully)
  const turn = Math.min(1, Math.abs(car.w) / 2.5);
  const dv = Math.hypot(side, along * (CRASH.longW + (1 - CRASH.longW) * turn)) * scale * (1 + CRASH.corner * turn);
  if (dv <= CRASH.dv0) return 0;
  const k = Math.pow(Math.min(1, (dv - CRASH.dv0) / (CRASH.dv1 - CRASH.dv0)), 0.7);
  const st = (CRASH.maxStun * k) / Math.sqrt(car.spec.mass || 1);
  if (st > car.stun) car.stun = st;
  return st;
}

export class Car {
  constructor(spec, index) {
    this.spec = spec;
    this.index = index;
    this.x = 0; this.z = 0; this.angle = 0;
    this.vx = 0; this.vz = 0; this.w = 0;
    this.y = 0; this.vy = 0; this.airborne = false;
    this.throttle = 0; this.brake = 0; this.steer = 0;
    this.steerVis = 0; // smoothed front wheel angle for rendering
    this.wheelSpin = 0;
    this.slip = 0; // lateral slip speed (for skid marks/sound)
    this.surface = 'normal';
    this.state = 'drive'; // drive | falling | out | hidden
    this.fallT = 0; this.fallKind = null; this.fallVX = 0; this.fallVZ = 0;
    this.tumble = 0; this.tumbleAxis = 0;
    this.groundSlope = 0;
    this.hitImpulse = 0; // last collision strength (sound)
    this.lastRamp = null;
    this.ghost = 0; // seconds of no car-car collisions (after respawn)
    this.stun = 0; // seconds of loose grip left after a crash
    this.draft = 0; // 0..1 slipstream strength (set by the game)
    this.turbo = 0; // seconds of turbo-start boost left
    this.bog = 0; // seconds of bogged-down launch left (gas held too early)
    this.drift = null; // drift cars: the slide in progress {dir, t, charge, level, outT, idleT}
    this.brakePrev = 0;
    this.level = 0; // tables with floors one above the other (PhysicsWorld.levels): the floor it is on
    this.lift = 0; // gliding: rising air under the wings (set by the world's tick)
  }
  get speed() { return Math.hypot(this.vx, this.vz); }
  get fwdSpeed() { return this.vx * Math.cos(this.angle) + this.vz * Math.sin(this.angle); }
  circles() {
    const c = Math.cos(this.angle), s = Math.sin(this.angle), a = this.spec.axle;
    return [[this.x + c * a, this.z + s * a], [this.x - c * a, this.z - s * a]];
  }
  place(x, z, angle) {
    this.x = x; this.z = z; this.angle = angle;
    this.vx = this.vz = this.w = 0; this.y = 0; this.vy = 0; this.airborne = false;
    this.state = 'drive'; this.tumble = 0; this.fallT = 0; this.slip = 0;
    this.stun = 0; this.draft = 0;
    this.spinner = null; this.oily = 0; this.wasSlick = false;
    this.drift = null; this.brakePrev = 0;
    this.level = 0; this.lift = 0;
  }
}

export class PhysicsWorld {
  constructor(track, opts = {}) {
    this.track = track;
    this.colliders = []; // static: circle | box | capsule  (+ h height)
    this.dynamics = []; // pushable round objects
    this.surfaces = [];
    this.holes = [];
    this.ramps = [];
    this.platforms = [];
    this.movers = []; // kinematic colliders moved by a function of time
    this.spinners = []; // turning discs that carry cars
    this.bounds = opts.bounds || null; // {minX,maxX,minZ,maxZ}
    this.fallOffEdges = opts.fallOffEdges ?? true;
    this.floorY = opts.floorY ?? -70;
    this.offroad = opts.offroad || null; // {kind, margin}
    this.gravity = GRAVITY * (opts.gravity ?? 1); // worlds can lower it (Mars)
    // {type, car, x, z, strength, mat}: mat = what was hit, from `mat` on a collider, mover, ramp or pushable object
    // ('ceramic', 'glass', 'metal', 'soft', 'sugar'...; samples.js HITS). Sound only: it never changes the driving.
    this.events = [];
    // Floors one above the other (The Big Cheese): [{}, { y, thick, solid(x, z) }], the second one `thick` units of
    // slab with its top at y, wherever solid() says so. What is added while curLevel is set belongs to that floor
    // only. A ramp on the lower floor that reaches the slab's edge at its height leads up; where there is no slab a
    // car drops to the floor below and drives on there. null: one floor, as on every other table.
    this.levels = null; this.curLevel = null;
    // A steady pull across the table (Fridge Door, an upright one): { x, z } units/s2 on the engine and brakes, and
    // `slip` units/s by which the tyres creep that way, times at(x, z) if given.
    this.pull = null;
    this.paceAt = null; // (car) -> share of top speed and engine the ground allows (Long Grass: mown or not), or null
  }

  addCollider(c) {
    c.h = c.h ?? 50;
    if (this.curLevel != null) c.level = this.curLevel;
    this.computeBB(c);
    this.colliders.push(c);
    return c;
  }
  computeBB(c) {
    if (c.type === 'circle') c.bb = [c.x - c.r, c.z - c.r, c.x + c.r, c.z + c.r];
    else if (c.type === 'box') {
      const ca = Math.abs(Math.cos(c.angle || 0)), sa = Math.abs(Math.sin(c.angle || 0));
      const ex = c.hw * ca + c.hd * sa, ez = c.hw * sa + c.hd * ca;
      c.bb = [c.x - ex, c.z - ez, c.x + ex, c.z + ez];
      c.cos = Math.cos(c.angle || 0); c.sin = Math.sin(c.angle || 0);
    } else if (c.type === 'capsule') {
      c.bb = [Math.min(c.x1, c.x2) - c.r, Math.min(c.z1, c.z2) - c.r, Math.max(c.x1, c.x2) + c.r, Math.max(c.z1, c.z2) + c.r];
    }
  }
  // Moving collider (a sweeping sprinkler arm, a sliding ruler, a swinging pendulum...).
  // fn(t) returns the shape's new placement at simulation time t: {x, z, angle} for circle/box,
  // {x1, z1, x2, z2} for capsule. Cars and pushable objects it hits are shoved along with it.
  addMover(c, fn) {
    c.moverFn = fn; c.mvx = 0; c.mvz = 0; c.mw = 0; c.v1 = [0, 0]; c.v2 = [0, 0];
    Object.assign(c, fn(0));
    this.addCollider(c);
    this.movers.push(c);
    return c;
  }
  updateMovers(t, dt) {
    for (const c of this.movers) {
      const s = c.moverFn(t);
      const fresh = c.lastT == null || Math.abs(t - c.lastT) > 0.25; // first update or a jump in time: no velocity
      c.lastT = t;
      // one that is put somewhere else in a single step (parked off the table until its turn) has no velocity either:
      // it would shoot a car it lands on right out of the world
      const x0 = c.type === 'capsule' ? c.x1 : c.x, z0 = c.type === 'capsule' ? c.z1 : c.z;
      const d = fresh || Math.hypot((s.x1 ?? s.x ?? x0) - x0, (s.z1 ?? s.z ?? z0) - z0) > MOVER_JUMP ? Infinity : dt;
      if (c.type === 'capsule') {
        const a = [c.x1, c.z1], b = [c.x2, c.z2];
        Object.assign(c, s);
        c.v1 = [(c.x1 - a[0]) / d, (c.z1 - a[1]) / d]; c.v2 = [(c.x2 - b[0]) / d, (c.z2 - b[1]) / d];
      } else {
        const px = c.x, pz = c.z, pa = c.angle || 0;
        Object.assign(c, s);
        c.mvx = (c.x - px) / d; c.mvz = (c.z - pz) / d; c.mw = wrapAngle((c.angle || 0) - pa) / d;
      }
      this.computeBB(c);
    }
  }
  // Velocity of a moving collider's surface at point (x, z).
  moverVelocityAt(c, x, z) {
    if (c.type === 'capsule') {
      const q = segDist(x, z, c.x1, c.z1, c.x2, c.z2);
      return [c.v1[0] + (c.v2[0] - c.v1[0]) * q.t, c.v1[1] + (c.v2[1] - c.v1[1]) * q.t];
    }
    return [c.mvx - c.mw * (z - c.z), c.mvz + c.mw * (x - c.x)];
  }
  addDynamic(d) {
    Object.assign(d, { vx: 0, vz: 0, home: [d.x, d.z], state: 'live', t: 0, rolled: 0 });
    d.m = d.m ?? 2.5; d.h = d.h ?? d.r * 2;
    this.dynamics.push(d);
    return d;
  }
  addSurface(s) {
    // {kind, circle:{x,z,r}} or {kind, poly:[[x,z]...]}
    if (s.poly) {
      let a = Infinity, b = Infinity, c = -Infinity, d = -Infinity;
      for (const [x, z] of s.poly) { a = Math.min(a, x); b = Math.min(b, z); c = Math.max(c, x); d = Math.max(d, z); }
      s.bb = [a, b, c, d];
    } else s.bb = [s.x - s.r, s.z - s.r, s.x + s.r, s.z + s.r];
    if (this.curLevel != null) s.level = this.curLevel;
    this.surfaces.push(s);
    return s;
  }
  // Hole: circle {x, z, r} or rectangle {x, z, hw, hd, angle}. Set `open = false` to close it (trapdoors).
  addHole(h) {
    if (h.hw != null) { h.cos = Math.cos(h.angle || 0); h.sin = Math.sin(h.angle || 0); h.r = h.r ?? Math.hypot(h.hw, h.hd); }
    if (this.curLevel != null) h.level = this.curLevel;
    this.holes.push(h);
    return h;
  }
  // Is (x, z) over an open hole, shrunk by `inset`?
  inHole(h, x, z, inset = 0) {
    if (h.open === false) return false;
    if (h.hw != null) {
      const dx = x - h.x, dz = z - h.z;
      const a = dx * h.cos + dz * h.sin, b = -dx * h.sin + dz * h.cos;
      return Math.abs(a) < h.hw - inset && Math.abs(b) < h.hd - inset;
    }
    return (x - h.x) ** 2 + (z - h.z) ** 2 < (h.r - inset) ** 2;
  }
  // Spinner: a turning disc (gear, turntable, roundabout) that carries cars and objects round.
  // {x, z, r, h (deck height, 0 = flush with the table), angleFn(t) -> radians}. Leaving it at speed flings you.
  addSpinner(sp) {
    sp.h = sp.h ?? 0; sp.theta = sp.angleFn(0); sp.dTheta = 0; sp.omega = 0; sp.lastT = null;
    sp.fling = sp.fling ?? 1; sp.pull = sp.pull ?? 0.5;
    this.spinners.push(sp);
    return sp;
  }
  updateSpinners(t, dt) {
    for (const sp of this.spinners) {
      const th = sp.angleFn(t);
      const fresh = sp.lastT == null || Math.abs(t - sp.lastT) > 0.25;
      sp.dTheta = fresh ? 0 : wrapAngle(th - sp.theta);
      sp.omega = fresh ? 0 : sp.dTheta / dt;
      sp.theta = th; sp.lastT = t;
    }
  }
  spinnerAt(x, z, y = 0) {
    for (const sp of this.spinners) {
      if ((x - sp.x) ** 2 + (z - sp.z) ** 2 < sp.r * sp.r && Math.abs(y - sp.h) < 0.6) return sp;
    }
    return null;
  }
  // carry everything standing on a spinner round with it
  carrySpinners(cars, dt) {
    if (!this.spinners.length) return;
    const rot = (o, sp, turnHeading) => {
      const cs = Math.cos(sp.dTheta), sn = Math.sin(sp.dTheta);
      const rx = o.x - sp.x, rz = o.z - sp.z;
      o.x = sp.x + rx * cs - rz * sn; o.z = sp.z + rx * sn + rz * cs;
      if (turnHeading) {
        o.angle = wrapAngle(o.angle + sp.dTheta);
        const vx = o.vx * cs - o.vz * sn, vz = o.vx * sn + o.vz * cs; o.vx = vx; o.vz = vz;
      }
    };
    for (const car of cars) {
      if (car.state !== 'drive') { car.spinner = null; continue; }
      const sp = car.airborne ? null : this.spinnerAt(car.x, car.z, car.y);
      if (car.spinner && car.spinner !== sp) {
        // left a disc: keep its surface speed (the fling)
        const o = car.spinner, rx = car.x - o.x, rz = car.z - o.z;
        car.vx += -o.omega * rz * o.fling; car.vz += o.omega * rx * o.fling;
      }
      if (sp && sp !== car.spinner && car.spinner == null) {
        // stepping on: speed relative to the moving deck
        const rx = car.x - sp.x, rz = car.z - sp.z;
        car.vx -= -sp.omega * rz * 0.5; car.vz -= sp.omega * rx * 0.5;
      }
      car.spinner = sp;
      if (!sp) continue;
      rot(car, sp, true);
      // a fast disc pushes you outward
      const rx = car.x - sp.x, rz = car.z - sp.z, rr = Math.hypot(rx, rz) || 1;
      const a = sp.omega * sp.omega * rr * sp.pull;
      car.vx += (rx / rr) * a * dt; car.vz += (rz / rr) * a * dt;
    }
    for (const d of this.dynamics) {
      if (d.state !== 'live') continue;
      const sp = this.spinnerAt(d.x, d.z, sp0h(this, d));
      if (sp) rot(d, sp, false);
    }
  }
  // Ramp: rises from 0 at its start to `height` at its end along `angle`. Rect centred at x,z.
  addRamp(r) {
    r.cos = Math.cos(r.angle); r.sin = Math.sin(r.angle);
    if (this.curLevel != null) r.level = this.curLevel;
    this.ramps.push(r);
    return r;
  }
  // Flat raised area you can drive on (e.g. a book). Its sides block cars lower than its top.
  addPlatform(p) {
    p.cos = Math.cos(p.angle || 0); p.sin = Math.sin(p.angle || 0);
    if (this.curLevel != null) p.level = this.curLevel;
    this.platforms.push(p);
    return p;
  }

  surfaceAt(x, z, carTrackLateral = 0, w = 14, level = 0) {
    for (let i = this.surfaces.length - 1; i >= 0; i--) {
      const s = this.surfaces[i];
      if (x < s.bb[0] || x > s.bb[2] || z < s.bb[1] || z > s.bb[3] || (s.level != null && s.level !== level)) continue;
      if (s.poly ? pointInPoly(x, z, s.poly) : (x - s.x) ** 2 + (z - s.z) ** 2 < s.r * s.r) return s.kind;
    }
    if (this.offroad && Math.abs(carTrackLateral) > w / 2 + (this.offroad.margin ?? 1)) return this.offroad.kind;
    return 'normal';
  }

  // Name of the liquid at a place ('jam', 'milk'...: `liquid` of a surface), for looks and sound only.
  liquidAt(x, z) {
    for (const s of this.surfaces) if (s.liquid && x >= s.bb[0] && x <= s.bb[2] && z >= s.bb[1] && z <= s.bb[3] && pointInPoly(x, z, s.poly)) return s.liquid;
    return null;
  }

  // Ground height under (x,z) and ramp slope information.
  groundAt(x, z, level = 0) {
    let g = 0, ramp = null, slope = 0;
    if (level) { const U = this.levels[level]; if (U.solid(x, z)) g = U.y; else level = 0; } // (over a gap in it: the floor below)
    for (const r of this.ramps) {
      if (r.level != null && r.level !== level) continue;
      const dx = x - r.x, dz = z - r.z;
      const a = dx * r.cos + dz * r.sin, b = -dx * r.sin + dz * r.cos;
      if (Math.abs(a) <= r.len / 2 && Math.abs(b) <= r.wid / 2) {
        const h = r.height * (a + r.len / 2) / r.len + (r.base || 0);
        if (h > g) { g = h; ramp = r; slope = r.height / r.len; }
      }
    }
    for (const p of this.platforms) {
      if (p.level != null && p.level !== level) continue;
      const dx = x - p.x, dz = z - p.z;
      const a = dx * p.cos + dz * p.sin, b = -dx * p.sin + dz * p.cos;
      if (Math.abs(a) <= p.hw && Math.abs(b) <= p.hd && p.h > g) { g = p.h; ramp = null; slope = 0; }
    }
    for (const sp of this.spinners) {
      if (sp.h > g && (x - sp.x) ** 2 + (z - sp.z) ** 2 <= sp.r * sp.r) { g = sp.h; ramp = null; slope = 0; }
    }
    return { g, ramp, slope };
  }

  insideBounds(x, z) {
    const b = this.bounds;
    if (!b) return true;
    if (b.poly) return pointInPoly(x, z, b.poly);
    return x >= b.minX && x <= b.maxX && z >= b.minZ && z <= b.maxZ;
  }

  // Floors one above the other: up at the head of a ramp, down where the slab has a gap. A car that has sunk a unit
  // into a gap is past saving (a quick one skips a small hole): it stops at the far wall of the gap and lands below.
  changeLevel(car, dt) {
    const U = this.levels[1];
    if (car.level === 1) {
      if (car.y >= U.y - 1 || U.solid(car.x, car.z)) return;
      car.level = 0; car.dropT = 0;
      this.events.push({ type: 'drop', car });
      return;
    }
    const solid = U.solid(car.x, car.z);
    if (car.dropT != null) {
      car.dropT += dt;
      if (car.y < U.y - (U.thick ?? 3) || !car.airborne) car.dropT = null;
      else if (solid) { car.x -= car.vx * dt; car.z -= car.vz * dt; car.vx *= -0.15; car.vz *= -0.15; }
    } else if (solid && car.y > U.y - 1) { car.level = 1; }
    else if (solid && car.y > U.y - (U.thick ?? 3) - 1.4 && car.airborne) { car.y = U.y - (U.thick ?? 3) - 1.4; car.vy = Math.min(0, car.vy); } // (the ceiling)
  }

  // Wings (spec.glide: the rubber duck off the windowsill): in the air it steers in wide curves, keeps its speed and
  // sinks slowly, faster in a turn. Returns [vLong, vLat]; the sinking is in glideSink().
  glide(car, vLong, vLat, dt, mul) {
    const G = car.spec.glide;
    let v = Math.hypot(vLong, vLat);
    v += (G.speed * mul - v) * (1 - Math.exp(-G.ease * dt));
    vLat *= Math.exp(-G.grip * dt);
    car.w += (car.steer * G.turn - car.w) * (1 - Math.exp(-6 * dt));
    car.slip = 0;
    DM[0] = Math.sqrt(Math.max(0, v * v - vLat * vLat)); DM[1] = vLat;
    return DM;
  }

  // ---- collision primitives: return {nx, nz, pen} pushing the circle out, or null
  circleVsCollider(px, pz, r, c) {
    if (c.type === 'circle') {
      const dx = px - c.x, dz = pz - c.z;
      const d = Math.hypot(dx, dz), R = r + c.r;
      if (d >= R) return null;
      if (d < 1e-6) return { nx: 1, nz: 0, pen: R };
      return { nx: dx / d, nz: dz / d, pen: R - d };
    }
    if (c.type === 'capsule') {
      const q = segDist(px, pz, c.x1, c.z1, c.x2, c.z2);
      const R = r + c.r;
      if (q.d >= R) return null;
      const dx = px - q.cx, dz = pz - q.cz, d = q.d || 1e-6;
      return { nx: dx / d, nz: dz / d, pen: R - q.d };
    }
    if (c.type === 'box') {
      const dx = px - c.x, dz = pz - c.z;
      const lx = dx * c.cos + dz * c.sin, lz = -dx * c.sin + dz * c.cos;
      const cx = clamp(lx, -c.hw, c.hw), cz = clamp(lz, -c.hd, c.hd);
      let ox = lx - cx, oz = lz - cz;
      let d = Math.hypot(ox, oz);
      let nlx, nlz, pen;
      if (d > 1e-6) {
        if (d >= r) return null;
        nlx = ox / d; nlz = oz / d; pen = r - d;
      } else {
        // centre inside the box: push out along the smallest axis
        const px1 = c.hw - Math.abs(lx), pz1 = c.hd - Math.abs(lz);
        if (px1 < pz1) { nlx = Math.sign(lx) || 1; nlz = 0; pen = px1 + r; }
        else { nlx = 0; nlz = Math.sign(lz) || 1; pen = pz1 + r; }
      }
      return { nx: nlx * c.cos - nlz * c.sin, nz: nlx * c.sin + nlz * c.cos, pen };
    }
    return null;
  }

  // Platform sides act as walls for cars below their top.
  platformAsBox(p) {
    return { type: 'box', x: p.x, z: p.z, hw: p.hw, hd: p.hd, cos: p.cos, sin: p.sin, h: p.h };
  }

  // drift cars: start a slide on a brake tap while steering, end it when the driver steers out (boost if charged)
  driftControl(car, vLong, dt, stunK) {
    const D = DRIFT, brk = car.brake, tapped = brk > 0.3 && car.brakePrev <= 0.3;
    car.brakePrev = brk;
    const d = car.drift;
    if (!d) {
      // (CPU drivers brake into corners while steering too: they set noDriftTap except when they mean it)
      if (tapped && !car.noDriftTap && Math.abs(car.steer) >= D.minSteer && vLong > D.minSpeed && stunK < 0.3) {
        car.drift = { dir: Math.sign(car.steer), t: 0, charge: 0, level: 0, outT: 0, idleT: 0 };
        this.events.push({ type: 'driftStart', car });
      }
      return;
    }
    d.t += dt;
    const k = car.steer * d.dir, speed = Math.hypot(car.vx, car.vz);
    // (also when something knocked the car the wrong way, e.g. the side of a ramp: the body would whip round)
    const back = Math.abs(wrapAngle(Math.atan2(car.vz, car.vx) - car.angle)) > 1.2;
    if (car.stun > D.stunEnd || speed < D.minEnd || back) { this.endDrift(car, false); return; }
    d.outT = k < D.out ? d.outT + dt : 0;
    d.idleT = Math.abs(car.steer) < 0.15 ? d.idleT + dt : 0;
    if (d.outT >= D.release || d.idleT >= D.fizzle) { this.endDrift(car, true); return; }
    // charge while really sliding at speed
    const vLat = -car.vx * Math.sin(car.angle) + car.vz * Math.cos(car.angle);
    if (speed > 20 && Math.abs(vLat) > speed * 0.2) {
      d.charge += dt;
      const lvl = d.charge >= D.levels[1] ? 2 : d.charge >= D.levels[0] ? 1 : 0;
      if (lvl > d.level) { d.level = lvl; this.events.push({ type: 'driftLevel', car, level: lvl }); }
    }
  }

  endDrift(car, boost) {
    const d = car.drift;
    car.drift = null;
    if (boost && d && d.level > 0) {
      car.turbo = Math.max(car.turbo, DRIFT.boost[d.level - 1]);
      this.events.push({ type: 'driftBoost', car, level: d.level });
    }
  }

  // one step of a slide: the path turns as the steering asks, the body swings to its slip angle,
  // the engine pulls along the path. Returns [vLong, vLat] in the car's frame before it turns.
  driftMove(car, top, accMul, S, dt) {
    const D = DRIFT, d = car.drift, sp = car.spec;
    const c = Math.cos(car.angle), s = Math.sin(car.angle);
    let v = Math.hypot(car.vx, car.vz), th = Math.atan2(car.vz, car.vx);
    // steering into the slide tightens it; a little the other way (short of steering out) widens it
    const into = Math.max(-0.3, Math.min(1, car.steer * d.dir));
    const topD = top * D.top, thr = car.throttle, brk = d.t > D.tap ? car.brake : 0;
    if (thr > 0 && v < topD) v += sp.accel * S.accel * accMul * thr * D.accel * (0.35 + 0.65 * Math.max(0, 1 - v / topD)) * dt;
    if (brk > 0) v = Math.max(0, v - sp.brake * 0.6 * brk * dt);
    v -= v * (D.scrub + S.drag * 0.02) * dt;
    if (v > topD) v -= (v - topD) * 2.5 * dt;
    // the path: slippery ground (slick, water) widens it
    const g = Math.min(1, v / 9) * (1 - 0.32 * Math.min(1, v / sp.maxSpeed));
    const omega = d.dir * sp.turnRate * g * (D.turn[0] + D.turn[1] * into) * Math.min(1, 0.3 + S.grip);
    th += omega * dt;
    // the body swings out to the slip angle (building up over the first moments of the slide)
    const beta = d.dir * (D.angle[0] + D.angle[1] * Math.max(0, into)) * Math.min(1, 0.3 + d.t / 0.2);
    car.w = omega + wrapAngle(th + beta - car.angle) * D.chase;
    const vx = Math.cos(th) * v, vz = Math.sin(th) * v;
    const vLat = -vx * s + vz * c;
    car.slip = Math.abs(vLat);
    DM[0] = vx * c + vz * s; DM[1] = vLat;
    return DM;
  }

  stepCar(car, dt, ctx) {
    const sp = car.spec;
    if (car.state === 'falling') {
      car.fallT += dt;
      car.vy -= this.gravity * dt;
      car.y += car.vy * dt;
      if (this.pull && this.pull.fall && car.fallKind === 'edge') { car.fallVX += this.pull.x * this.pull.fall * dt; car.fallVZ += this.pull.z * this.pull.fall * dt; }
      car.x += car.fallVX * dt; car.z += car.fallVZ * dt;
      car.fallVX *= Math.exp(-0.6 * dt); car.fallVZ *= Math.exp(-0.6 * dt);
      car.tumble += dt * (car.fallKind === 'hole' ? 2 : 7);
      if (car.fallKind === 'hole') { car.fallVX *= Math.exp(-6 * dt); car.fallVZ *= Math.exp(-6 * dt); }
      if (car.y < this.floorY) { car.y = this.floorY; car.fallVX = car.fallVZ = 0; }
      return;
    }
    if (car.state !== 'drive') return;
    car.ghost = Math.max(0, car.ghost - dt);
    // crash stun: full effect, then fading back to normal grip over the last CRASH.fade seconds
    const stunK = car.stun > 0 ? Math.min(1, car.stun / CRASH.fade) : 0;
    if (car.stun > 0) car.stun = Math.max(0, car.stun - dt);

    if (this.pull && !car.airborne) { car.vx += this.pull.x * dt; car.vz += this.pull.z * dt; }
    const c = Math.cos(car.angle), s = Math.sin(car.angle);
    let vLong = car.vx * c + car.vz * s;
    let vLat = -car.vx * s + car.vz * c;

    const lateral = ctx?.lateral ?? 0, tw = ctx?.trackW ?? 14;
    const kind = car.airborne ? 'normal' : this.surfaceAt(car.x, car.z, lateral, tw, car.level);
    car.surface = kind;
    // slick patches: a twitch on the way in, a wandering tail while on it, oily tyres for a moment after
    const onSlick = kind === 'slick' && !car.airborne;
    if (onSlick) {
      const spd = Math.hypot(car.vx, car.vz);
      if (!car.wasSlick && spd > 12) {
        const sgn = Math.sin(car.x * 12.9898 + car.z * 78.233 + car.index * 3.1) > 0 ? 1 : -1;
        car.w += sgn * (0.7 + 1.1 * Math.min(1, spd / 45));
      }
      car.slickT = (car.slickT || 0) + dt;
      car.w += Math.sin(car.slickT * 5.3 + car.index * 2.1) * spd * 0.06 * dt;
      car.oily = 0.6;
    } else if (car.oily > 0) car.oily = Math.max(0, car.oily - dt);
    car.wasSlick = onSlick;
    let S = SURFACES[kind] || SURFACES.normal;
    if (!onSlick && car.oily > 0 && kind !== 'slick') S = { ...S, grip: S.grip * (1 - 0.5 * car.oily / 0.6) };
    if (kind === 'slow' && sp.offroadGrip) S = { ...S, drag: S.drag * 0.45, top: Math.min(1, S.top + 0.2), accel: 0.95 };
    if (sp.hover && (kind === 'water' || kind === 'slow' || kind === 'sticky' || kind === 'rough')) S = { ...S, grip: 1, drag: S.drag * 0.25, top: Math.max(S.top, 0.92), accel: Math.max(S.accel, 0.9), spin: 0 };
    // speedMul scales top speed, accelMul the engine (catch-up, slipstream, turbo start)
    const top = sp.maxSpeed * S.top * (ctx?.speedMul ?? 1);
    const accMul = ctx?.accelMul ?? 1;

    if (!car.airborne && sp.drift) this.driftControl(car, vLong, dt, stunK);
    else if (sp.drift) car.brakePrev = car.brake; // (a brake pressed in the air is no tap on landing)
    if (!car.airborne && car.drift) {
      [vLong, vLat] = this.driftMove(car, top, accMul, S, dt);
    } else if (!car.airborne) {
      // engine & brakes
      const thr = car.throttle, brk = car.brake;
      if (thr > 0) {
        if (vLong < -1 && brk === 0) vLong += sp.brake * thr * dt; // throttle while rolling back = brake
        else {
          const room = Math.max(0, 1 - vLong / top);
          vLong += sp.accel * S.accel * accMul * thr * (0.35 + 0.65 * room) * dt * (vLong > top ? 0 : 1);
        }
      }
      if (brk > 0) {
        if (vLong > 1) vLong -= sp.brake * brk * dt;
        else vLong = Math.max(-sp.reverseMax, vLong - sp.accel * 0.6 * brk * dt);
      }
      // rolling resistance and drag
      const roll = sp.rolling + S.drag * Math.abs(vLong) * 0.9;
      if (thr === 0 || vLong > top) {
        const dec = (roll + (vLong > top ? (vLong - top) * 2.5 : 0)) * dt;
        vLong = Math.abs(vLong) <= dec ? 0 : vLong - Math.sign(vLong) * dec;
      } else {
        vLong -= Math.sign(vLong) * Math.min(Math.abs(vLong), S.drag * Math.abs(vLong) * dt);
      }
      vLong -= vLong * sp.drag * 0.02 * dt;

      // steering: yaw rate builds with speed, eases off near top speed
      const av = Math.abs(vLong);
      const g = Math.min(1, av / 9) * (1 - 0.32 * Math.min(1, av / sp.maxSpeed));
      const dir = vLong >= -0.5 ? 1 : -1;
      const targetW = car.steer * sp.turnRate * g * dir * (S.spin ? 1.15 : 1);
      // yaw follows target, faster with good grip; collisions can add spin which decays
      // (a crash stun loosens both, so impact spin and sideways shoves survive for a moment)
      const follow = 14 * Math.min(1.2, S.grip + 0.25) * (sp.yawFollow ?? 1) * (1 - CRASH.yaw * stunK);
      car.w += (targetW - car.w) * (1 - Math.exp(-follow * dt));

      // lateral grip (friction-limited: high lateral speeds slide)
      const maxLat = sp.latGrip * S.grip * dt * (1 - CRASH.grip * stunK);
      const before = vLat;
      vLat = Math.abs(vLat) <= maxLat ? 0 : vLat - Math.sign(vLat) * maxLat;
      car.slip = Math.abs(before);
    } else if (sp.glide) {
      [vLong, vLat] = this.glide(car, vLong, vLat, dt, ctx?.speedMul ?? 1);
    } else {
      car.w *= Math.exp(-1.5 * dt);
      car.slip = 0;
    }

    // velocity stays in world space; the heading turns and grip pulls the velocity round next step
    car.vx = c * vLong - s * vLat;
    car.vz = s * vLong + c * vLat;
    car.angle = wrapAngle(car.angle + car.w * dt);
    car.x += car.vx * dt;
    car.z += car.vz * dt;
    if (this.pull && !car.airborne) { const k = this.pull.slip * (this.pull.at ? this.pull.at(car.x, car.z) : 1) * Math.min(1, Math.abs(vLong) / 12) * dt, q = Math.hypot(this.pull.x, this.pull.z); car.x += k * this.pull.x / q; car.z += k * this.pull.z / q; }
    if (this.levels) this.changeLevel(car, dt);
    car.wheelSpin += vLong * dt / 0.55;
    car.steerVis += (car.steer - car.steerVis) * (1 - Math.exp(-12 * dt));

    // vertical: ramps, platforms, drops
    const gr = this.groundAt(car.x, car.z, car.level);
    if (sp.clearance) {
      // big wheels: ride up onto low obstacles instead of bumping into them
      for (const c of this.colliders) {
        if (c.h > sp.clearance || c.h <= gr.g || c.solid) continue;
        if (c.bb && (car.x < c.bb[0] - 1 || car.x > c.bb[2] + 1 || car.z < c.bb[1] - 1 || car.z > c.bb[3] + 1)) continue;
        if (this.circleVsCollider(car.x, car.z, 0.9, c)) { gr.g = c.h; gr.ramp = null; gr.slope = 0; }
      }
    }
    if (car.airborne) {
      if (sp.glide) car.vy += (car.lift - sp.glide.sink * (1 + sp.glide.bank * Math.abs(car.steer)) - car.vy) * (1 - Math.exp(-sp.glide.settle * dt));
      else car.vy -= this.gravity * dt;
      car.y += car.vy * dt;
      if (car.y <= gr.g) {
        const impact = -car.vy;
        car.y = gr.g; car.vy = 0; car.airborne = false;
        if (impact > 25) this.events.push({ type: 'land', car, strength: impact });
      }
    } else if (gr.g > car.y + (sp.stepUp ?? 0.9)) {
      // the side of a ramp or step: too high to climb, bounce back
      car.x -= car.vx * dt * 1.5; car.z -= car.vz * dt * 1.5;
      car.vx *= -0.3; car.vz *= -0.3;
      this.events.push({ type: 'hit', car, strength: 8, mat: gr.ramp ? gr.ramp.mat : null });
    } else {
      if (gr.g < car.y - 0.35) {
        // drove off something: keep upward speed from ramp slope
        car.airborne = true;
        const along = car.lastRamp ? (car.vx * car.lastRamp.cos + car.vz * car.lastRamp.sin) : 0;
        car.vy = car.lastRamp ? Math.max(0, along * car.groundSlope * LAUNCH) : 0;
        if (car.vy > 8) this.events.push({ type: 'jump', car, strength: car.vy });
      } else {
        car.y = gr.g;
      }
      car.lastRamp = gr.ramp; car.groundSlope = gr.slope;
    }

    // static collisions (two circles per car)
    car.hitImpulse = 0;
    const hits = this.collideCarStatic(car);
    if (hits > 0 && hits > 6) this.events.push({ type: 'hit', car, strength: hits, mat: car.hitMat });

    // falling off the table or into a hole
    if (!car.airborne || car.y < 0.5) {
      for (const h of this.holes) {
        if (h.level != null && h.level !== car.level) continue;
        if (this.inHole(h, car.x, car.z, 0.4)) { this.startFall(car, 'hole', h); return; }
      }
    }
    if (this.fallOffEdges && !this.insideBounds(car.x, car.z) && car.y < 1) this.startFall(car, 'edge');
  }

  startFall(car, kind, hole) {
    car.state = 'falling';
    car.fallKind = kind;
    car.fallT = 0;
    car.fallVX = car.vx * 0.8; car.fallVZ = car.vz * 0.8;
    car.vy = kind === 'hole' ? -10 : 8;
    car.tumbleAxis = Math.random() * Math.PI * 2;
    if (kind === 'hole' && hole) { car.fallVX = (hole.x - car.x) * 3; car.fallVZ = (hole.z - car.z) * 3; }
    this.events.push({ type: 'fall', car, kind });
  }

  // The colliders' bounding boxes and heights as flat arrays, refreshed once per fixed step (worlds move, raise and
  // lower colliders by writing their fields; game.js calls this before the cars are stepped). Every car and every
  // probe of a computer driver is tested against every collider, and nearly all are rejected by box or height:
  // reading that from numbers instead of from objects of a dozen shapes made the simulation 2 to 4 times faster
  // and stopped it producing garbage (Grund: 190 KB a step before).
  refreshColliderCache() {
    const cols = this.colliders, n = cols.length;
    if (!this.cH || this.cH.length !== n) { this.cBB = new Float64Array(n * 4); this.cH = new Float64Array(n); }
    const BB = this.cBB, H = this.cH;
    for (let i = 0; i < n; i++) {
      const c = cols[i], b = c.bb, o = i * 4;
      H[i] = c.h ?? NaN; // (no height: never skipped, as before)
      if (b) { BB[o] = b[0]; BB[o + 1] = b[1]; BB[o + 2] = b[2]; BB[o + 3] = b[3]; } else { BB[o] = BB[o + 1] = -Infinity; BB[o + 2] = BB[o + 3] = Infinity; }
    }
  }

  collideCarStatic(car) {
    let total = 0, top = 0;
    car.hitMat = null; // the material of the strongest contact
    const add = (j, mat) => { total += j; if (j > top) { top = j; car.hitMat = mat || null; } };
    const sp = car.spec, cols = this.colliders, n = cols.length, r = sp.r, clr = sp.clearance || 0;
    if (!this.cH || this.cH.length !== n) this.refreshColliderCache();
    const BB = this.cBB, H = this.cH, floors = this.levels;
    for (let pass = 0; pass < 2; pass++) {
      const circ = car.circles();
      for (let k = 0; k < 2; k++) {
        const px = circ[k][0], pz = circ[k][1];
        for (let i = 0; i < n; i++) {
          if (car.y >= H[i] - 0.2) continue;
          const o = i * 4;
          if (px + r < BB[o] || px - r > BB[o + 2] || pz + r < BB[o + 1] || pz - r > BB[o + 3]) continue;
          const c = cols[i];
          if (floors && c.level != null && c.level !== car.level) continue;
          if (clr && c.h <= clr && !c.solid) continue; // monster trucks drive over it
          const hit = this.circleVsCollider(px, pz, r, c);
          if (!hit) continue;
          const mv = c.moverFn ? this.moverVelocityAt(c, px - hit.nx * r, pz - hit.nz * r) : null;
          const j0 = this.resolveCarHit(car, hit, px, pz, c.bounce ?? 0.35, mv, c.kick || 0);
          if (j0 > 0) { c.hits = (c.hits || 0) + 1; if (c.kick) this.events[this.events.length - 1].mat = c.mat; }
          add(j0, c.mat);
        }
        for (const sp of this.spinners) {
          if (sp.h < 0.9 || car.y >= sp.h - 0.4) continue;
          if (this.groundAt(px, pz, car.level).g >= sp.h - 0.6) continue;
          const hit = this.circleVsCollider(px, pz, r, { type: 'circle', x: sp.x, z: sp.z, r: sp.r });
          if (hit) add(this.resolveCarHit(car, hit, px, pz, 0.3), sp.mat);
        }
        for (const p of this.platforms) {
          if (car.y >= p.h - 0.4 || (p.level != null && p.level !== car.level)) continue;
          // driving up a ramp onto the platform is allowed: only block when not on a ramp leading up
          const gr = this.groundAt(px, pz, car.level);
          if (gr.g >= p.h - 0.6) continue;
          const b = this.platformAsBox(p);
          const hit = this.circleVsCollider(px, pz, r, b);
          if (hit) add(this.resolveCarHit(car, hit, px, pz, 0.3), p.mat);
        }
        // walls at the bounds if the world doesn't let cars fall off
        if (!this.fallOffEdges && this.bounds && !this.bounds.poly) {
          const b = this.bounds;
          if (px - r < b.minX) add(this.resolveCarHit(car, { nx: 1, nz: 0, pen: b.minX - (px - r) }, px, pz, 0.4));
          if (px + r > b.maxX) add(this.resolveCarHit(car, { nx: -1, nz: 0, pen: px + r - b.maxX }, px, pz, 0.4));
          if (pz - r < b.minZ) add(this.resolveCarHit(car, { nx: 0, nz: 1, pen: b.minZ - (pz - r) }, px, pz, 0.4));
          if (pz + r > b.maxZ) add(this.resolveCarHit(car, { nx: 0, nz: -1, pen: pz + r - b.maxZ }, px, pz, 0.4));
        }
      }
    }
    return total;
  }

  resolveCarHit(car, hit, px, pz, e, mv = null, kick = 0) {
    car.x += hit.nx * hit.pen;
    car.z += hit.nz * hit.pen;
    const vn = (car.vx - (mv ? mv[0] : 0)) * hit.nx + (car.vz - (mv ? mv[1] : 0)) * hit.nz;
    if (vn >= 0) return 0;
    if (kick > 0) {
      // kicker: always fire the car away at least at `kick` speed
      const add = kick - vn;
      car.vx += hit.nx * add; car.vz += hit.nz * add;
      car.w += (car.index % 2 ? 1 : -1) * Math.min(2.5, add * 0.04);
      stunCar(car, hit.nx * add, hit.nz * add, CRASH.wallStun);
      car.hitImpulse = Math.max(car.hitImpulse, add);
      this.events.push({ type: 'hit', car, strength: Math.max(14, add) });
      return add;
    }
    // hard, square-on hits bounce back a little more (rubber-ringed cars more still: spec.wallBounce)
    const eh = e + (car.spec.wallBounce || 0) + 0.15 * clamp((-vn - 15) / 20, 0, 1);
    const j = -(1 + eh) * vn;
    const vx0 = car.vx, vz0 = car.vz;
    car.vx += hit.nx * j;
    car.vz += hit.nz * j;
    // tangential scrub
    const tx = -hit.nz, tz = hit.nx;
    const vt = car.vx * tx + car.vz * tz;
    const scrub = this.wallScrub ?? 0.12; // Pro: walls cost more (PRO.wallScrub in game.js)
    car.vx -= tx * vt * scrub; car.vz -= tz * vt * scrub;
    // spin from off-centre impact
    const rx = px - car.x, rz = pz - car.z;
    const torque = rx * hit.nz * j - rz * hit.nx * j;
    car.w += torque * CRASH.wallSpin;
    // a hard hit twists the car: the nose swings round towards the wall's direction
    if (j > 16) {
      const cross = Math.cos(car.angle) * hit.nz - Math.sin(car.angle) * hit.nx;
      const sgn = Math.abs(cross) > 0.05 ? Math.sign(cross) : (car.index % 2 ? 1 : -1);
      car.w += sgn * Math.min(1.5, (j - 16) * CRASH.wallKick);
    }
    stunCar(car, car.vx - vx0, car.vz - vz0, CRASH.wallStun);
    car.hitImpulse = Math.max(car.hitImpulse, j);
    return j;
  }

  collideCars(cars) {
    for (let i = 0; i < cars.length; i++) {
      const a = cars[i];
      if (a.state !== 'drive' || a.ghost > 0) continue;
      for (let j = i + 1; j < cars.length; j++) {
        const b = cars[j];
        if (b.state !== 'drive' || b.ghost > 0) continue;
        if (Math.abs(a.y - b.y) > 1.6) continue;
        if (Math.abs(a.x - b.x) > 8 || Math.abs(a.z - b.z) > 8) continue;
        const ca = a.circles(), cb = b.circles();
        for (const p of ca) for (const q of cb) {
          const dx = p[0] - q[0], dz = p[1] - q[1];
          const R = a.spec.r + b.spec.r;
          const d2 = dx * dx + dz * dz;
          if (d2 >= R * R) continue;
          const d = Math.sqrt(d2) || 1e-4;
          const nx = dx / d, nz = dz / d, pen = R - d;
          const ma = a.spec.mass, mb = b.spec.mass, tot = ma + mb;
          a.x += nx * pen * (mb / tot); a.z += nz * pen * (mb / tot);
          b.x -= nx * pen * (ma / tot); b.z -= nz * pen * (ma / tot);
          const rvx = a.vx - b.vx, rvz = a.vz - b.vz;
          const vn = rvx * nx + rvz * nz;
          if (vn >= 0) continue;
          // bouncy vehicles (bumper cars) spring apart harder; spin and stun stay those of a normal hit
          const e = Math.max(a.spec.carBounce ?? CRASH.carE, b.spec.carBounce ?? CRASH.carE);
          const jimp = -(1 + e) * vn / (1 / ma + 1 / mb);
          const jk = e === CRASH.carE ? jimp : jimp * (1 + CRASH.carE) / (1 + e);
          a.vx += nx * jimp / ma; a.vz += nz * jimp / ma;
          b.vx -= nx * jimp / mb; b.vz -= nz * jimp / mb;
          // spin from off-centre contact (heavier cars turn less), then knock both loose
          const rax = p[0] - a.x, raz = p[1] - a.z, rbx = q[0] - b.x, rbz = q[1] - b.z;
          a.w += (rax * nz - raz * nx) * jk * CRASH.carSpin / ma;
          b.w -= (rbx * nz - rbz * nx) * jk * CRASH.carSpin / mb;
          stunCar(a, nx * jk / ma, nz * jk / ma);
          stunCar(b, -nx * jk / mb, -nz * jk / mb);
          if (jimp > 6) this.events.push({ type: 'bump', car: a, other: b, strength: jimp, x: (p[0] + q[0]) / 2, z: (p[1] + q[1]) / 2 });
        }
      }
    }
  }

  stepDynamics(dt, cars) {
    const D = this.dynamics;
    for (const d of D) {
      if (d.state === 'sunk') {
        d.t += dt;
        if (d.t > (d.respawn ?? 6)) {
          // put it back home if nothing is there
          let free = true;
          for (const car of cars) if (Math.hypot(car.x - d.home[0], car.z - d.home[1]) < d.r + 3) free = false;
          if (free) { d.x = d.home[0]; d.z = d.home[1]; d.vx = d.vz = 0; d.state = 'live'; d.y = 0; d.t = 0; d.pop = 1; }
        }
        continue;
      }
      if (d.state === 'falling') {
        d.t += dt;
        d.vy = (d.vy ?? 0) - this.gravity * dt;
        d.y = (d.y ?? 0) + d.vy * dt;
        d.x += d.vx * dt; d.z += d.vz * dt;
        d.vx *= Math.exp(-8 * dt); d.vz *= Math.exp(-8 * dt);
        if (d.y < -d.r * 3) { d.state = 'sunk'; d.t = 0; }
        continue;
      }
      // rolling friction
      const sp = Math.hypot(d.vx, d.vz);
      if (sp > 0) {
        const dec = (d.friction ?? 9) * dt;
        const k = sp <= dec ? 0 : (sp - dec) / sp;
        d.vx *= k; d.vz *= k;
      }
      d.x += d.vx * dt; d.z += d.vz * dt;
      d.rolled = Math.hypot(d.vx, d.vz) * dt;
      d.dirx = d.vx; d.dirz = d.vz;
      // static
      for (const c of this.colliders) {
        if (c.bb && (d.x + d.r < c.bb[0] || d.x - d.r > c.bb[2] || d.z + d.r < c.bb[1] || d.z - d.r > c.bb[3])) continue;
        const hit = this.circleVsCollider(d.x, d.z, d.r, c);
        if (!hit) continue;
        d.x += hit.nx * hit.pen; d.z += hit.nz * hit.pen;
        const mv = c.moverFn ? this.moverVelocityAt(c, d.x - hit.nx * d.r, d.z - hit.nz * d.r) : [0, 0];
        const vn = (d.vx - mv[0]) * hit.nx + (d.vz - mv[1]) * hit.nz;
        if (vn < 0 && c.kick) { d.vx += hit.nx * (c.kick - vn); d.vz += hit.nz * (c.kick - vn); c.hits = (c.hits || 0) + 1; this.events.push({ type: 'clack', strength: 20, x: d.x, z: d.z, mat: d.mat }); }
        else if (vn < 0) { const e = c.bounce ?? 0.6; d.vx -= (1 + e) * vn * hit.nx; d.vz -= (1 + e) * vn * hit.nz; if (-vn > 10) this.events.push({ type: 'clack', strength: -vn, x: d.x, z: d.z, mat: d.mat }); }
      }
      for (const h of this.holes) {
        if (h.hw != null ? this.inHole(h, d.x, d.z, d.r * 0.15) : this.inHole(h, d.x, d.z, h.r * 0.15)) {
          d.state = 'falling'; d.t = 0; d.vy = 0; d.y = 0;
          d.vx = (h.x - d.x) * 4; d.vz = (h.z - d.z) * 4;
          this.events.push({ type: 'pocket', x: d.x, z: d.z, strength: 10 });
        }
      }
    }
    // dynamic vs dynamic
    for (let i = 0; i < D.length; i++) {
      const a = D[i]; if (a.state !== 'live') continue;
      for (let j = i + 1; j < D.length; j++) {
        const b = D[j]; if (b.state !== 'live') continue;
        const dx = a.x - b.x, dz = a.z - b.z, R = a.r + b.r;
        const d2 = dx * dx + dz * dz;
        if (d2 >= R * R) continue;
        const d = Math.sqrt(d2) || 1e-4, nx = dx / d, nz = dz / d, pen = R - d;
        const tot = a.m + b.m;
        a.x += nx * pen * b.m / tot; a.z += nz * pen * b.m / tot;
        b.x -= nx * pen * a.m / tot; b.z -= nz * pen * a.m / tot;
        const vn = (a.vx - b.vx) * nx + (a.vz - b.vz) * nz;
        if (vn >= 0) continue;
        const jj = -(1 + 0.92) * vn / (1 / a.m + 1 / b.m);
        a.vx += nx * jj / a.m; a.vz += nz * jj / a.m;
        b.vx -= nx * jj / b.m; b.vz -= nz * jj / b.m;
        if (-vn > 6) this.events.push({ type: 'clack', strength: -vn, x: (a.x + b.x) / 2, z: (a.z + b.z) / 2, mat: a.mat || b.mat });
      }
    }
    // cars vs dynamic
    for (const car of cars) {
      if (car.state !== 'drive' || car.y > 2) continue;
      for (const d of D) {
        if (d.state !== 'live') continue;
        if (Math.abs(car.x - d.x) > d.r + 6 || Math.abs(car.z - d.z) > d.r + 6) continue;
        for (const p of car.circles()) {
          const dx = p[0] - d.x, dz = p[1] - d.z, R = car.spec.r + d.r;
          const d2 = dx * dx + dz * dz;
          if (d2 >= R * R) continue;
          const dd = Math.sqrt(d2) || 1e-4, nx = dx / dd, nz = dz / dd, pen = R - dd;
          const ma = car.spec.mass, mb = d.m, tot = ma + mb;
          car.x += nx * pen * mb / tot; car.z += nz * pen * mb / tot;
          d.x -= nx * pen * ma / tot; d.z -= nz * pen * ma / tot;
          const vn = (car.vx - d.vx) * nx + (car.vz - d.vz) * nz;
          if (vn >= 0) continue;
          const jj = -(1 + 0.5) * vn / (1 / ma + 1 / mb);
          car.vx += nx * jj / ma; car.vz += nz * jj / ma;
          d.vx -= nx * jj / mb; d.vz -= nz * jj / mb;
          const rx = p[0] - car.x, rz = p[1] - car.z;
          car.w += (rx * nz - rz * nx) * jj * CRASH.objSpin / ma;
          // heavy objects (relative to the car) knock it loose; light ones barely do
          stunCar(car, nx * jj / ma, nz * jj / ma, CRASH.objStun * Math.min(1, mb / ma));
          if (jj > 5) this.events.push({ type: 'bump', car, strength: jj, x: d.x, z: d.z, obj: true, mat: d.mat });
        }
      }
    }
  }
}

// height used to decide whether a pushable object rides on a spinner deck
function sp0h(world, d) { const g = world.groundAt(d.x, d.z).g; return g; }
