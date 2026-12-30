// The four vehicles of the Topsy-Turvy Cup: a ride-on mower, a horseshoe magnet on wheels, a rubber duck with wheels and
// wings, a clockwork mouse. Here are their simple versions built in code (the fallback for models/<type>.car, like the
// ones in cars.js) and the movement of their parts, which works for both: a part is a node in `model.nodes`.
import * as THREE from '../vendor/three.bundle.js';
import { RoundedBoxGeometry } from '../vendor/three.bundle.js';

const PI = Math.PI, damp = (a, b, k, dt) => a + (b - a) * (1 - Math.exp(-k * dt));
export const TOYS = new Set(['mower', 'magnet', 'duck', 'mouse']);

let M2 = null;
function extraMats() {
  if (M2) return M2;
  const std = (color, roughness, metalness = 0) => new THREE.MeshStandardMaterial({ color, roughness, metalness });
  M2 = {
    steel: std(0xdfe3e8, 0.22, 1), brass: std(0xe0ac45, 0.28, 1), orange: new THREE.MeshPhysicalMaterial({ color: 0xff8a1c, roughness: 0.35, clearcoat: 0.6 }),
    straw: std(0xe8c36a, 0.8), skin: std(0xf2c79a, 0.7), denim: std(0x35538a, 0.85), pink: std(0xf29bb0, 0.6), tail: std(0x3b3440, 0.5), eye: std(0x101014, 0.12), seat: std(0x26282c, 0.7),
  };
  return M2;
}
export const isToyMat = (m) => !!M2 && Object.values(M2).includes(m); // shared by every car: disposeCar() leaves them alone

// h: { mats, bodyMat, makeWheel, merge, decal } from cars.js
export function buildToy(type, colorDef, num, h) {
  const M = h.mats, X = extraMats(), body = h.bodyMat(colorDef.body), dark = h.bodyMat(colorDef.dark);
  const root = new THREE.Group(), tilt = new THREE.Group(), wheels = [], nodes = {};
  root.add(tilt);
  const G = {
    box: (x, y, z, r = 0.1) => new RoundedBoxGeometry(x, y, z, 2, Math.min(r, x / 2.1, y / 2.1, z / 2.1)),
    cyl: (a, b, l, n = 18) => new THREE.CylinderGeometry(a, b, l, n), sph: (r, n = 20) => new THREE.SphereGeometry(r, n, Math.round(n * 0.7)),
    tor: (R, r, arc = PI * 2, n = 20) => new THREE.TorusGeometry(R, r, 8, n, arc), cone: (r, l, n = 14) => new THREE.ConeGeometry(r, l, n),
  };
  const put = (geo, mat, x = 0, y = 0, z = 0, o = {}) => {
    const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.rotation.set(o.rx || 0, o.ry || 0, o.rz || 0, 'YXZ'); m.scale.set(o.sx ?? 1, o.sy ?? 1, o.sz ?? 1);
    m.castShadow = m.receiveShadow = true; (o.to || tilt).add(m); return m;
  };
  const node = (name, x, y, z) => { const g = new THREE.Group(); g.position.set(x, y, z); tilt.add(g); (nodes[name] ||= []).push(g); return g; };
  const wheel = (x, z, r, w, front, rim = M.rim) => {
    const pivot = new THREE.Group(), spinner = h.makeWheel(r, w, rim, M);
    pivot.position.set(x, r, z); pivot.add(spinner); tilt.add(pivot); wheels.push({ pivot, spinner, front, r });
  };
  const number = (x, y, z, s = 0.42, rz = 0) => { const m = put(new THREE.CircleGeometry(s, 24), h.decal(num, colorDef), x, y, z, { rx: -PI / 2 }); m.rotation.set(-PI / 2, rz, 0); m.castShadow = false; };

  if (type === 'mower') {
    put(G.box(1.75, 0.72, 1.1, 0.24), body, 1.15, 0.98, 0);
    put(G.box(0.1, 0.46, 0.8, 0.04), M.black, 2.03, 0.9, 0); for (const z of [-0.33, 0.33]) put(G.sph(0.13, 12), M.head, 2.06, 1.12, z);
    put(G.box(3.3, 0.2, 0.9, 0.06), M.black, 0, 0.56, 0);
    put(G.box(1.5, 0.26, 2.75, 0.13), dark, 0.05, 0.4, 0); put(G.box(0.7, 0.2, 0.6, 0.08), M.black, -0.1, 0.4, 1.5); // the deck with its chute
    put(G.box(1.25, 0.4, 1.7, 0.16), body, -1.2, 0.98, 0); // rear wings
    put(G.box(0.62, 0.14, 0.75, 0.06), X.seat, -0.75, 1.24, 0); put(G.box(0.14, 0.62, 0.75, 0.06), X.seat, -1.08, 1.52, 0, { rz: 0.15 });
    put(G.box(0.95, 0.85, 1.5, 0.2), X.straw, -2.0, 1.1, 0); // the grass bag
    put(G.cyl(0.04, 0.04, 0.7, 8), M.black, 0.02, 1.4, 0, { rz: 0.5 }); put(G.tor(0.27, 0.05), M.black, -0.15, 1.7, 0, { ry: PI / 2, rx: 0.5 });
    const who = node('driver', -0.72, 1.3, 0);
    put(G.box(0.46, 0.62, 0.6, 0.18), X.denim, 0, 0.3, 0, { to: who }); put(G.sph(0.27), X.skin, 0.02, 0.8, 0, { to: who });
    put(G.cyl(0.52, 0.55, 0.05, 20), X.straw, 0.02, 0.96, 0, { to: who }); put(G.cyl(0.24, 0.29, 0.24, 16), X.straw, 0.02, 1.08, 0, { to: who });
    for (const z of [-0.3, 0.3]) put(G.cyl(0.08, 0.08, 0.55, 8), X.denim, 0.28, 0.4, z, { to: who, rz: 1.15 });
    wheel(1.35, -0.92, 0.42, 0.36, true, X.brass); wheel(1.35, 0.92, 0.42, 0.36, true, X.brass); wheel(-1.2, -1.02, 0.72, 0.5, false, X.brass); wheel(-1.2, 1.02, 0.72, 0.5, false, X.brass);
    number(1.1, 1.36, 0);
  } else if (type === 'magnet') {
    // a horseshoe lying flat, its poles in front
    const s = new THREE.Shape(), R = 1.32, q = 0.62;
    s.moveTo(0.95, R); s.lineTo(-0.55, R); s.absarc(-0.55, 0, R, PI / 2, PI * 1.5, false); s.lineTo(0.95, -R); s.lineTo(0.95, -q); s.lineTo(-0.5, -q); s.absarc(-0.5, 0, q, PI * 1.5, PI / 2, true); s.lineTo(0.95, q); s.closePath();
    const g = new THREE.ExtrudeGeometry(s, { depth: 0.6, bevelEnabled: true, bevelSize: 0.08, bevelThickness: 0.08, bevelSegments: 3, curveSegments: 20 }); g.rotateX(-PI / 2);
    put(g, body, 0, 0.55, 0);
    for (const z of [-1, 1]) { put(G.box(0.95, 0.74, 0.86, 0.06), X.steel, 1.46, 0.85, z * 0.97); put(G.box(0.12, 0.76, 0.88, 0.04), dark, 0.95, 0.85, z * 0.97); }
    put(G.box(2.4, 0.3, 1.1, 0.1), M.black, -0.1, 0.5, 0);
    put(G.sph(0.52), M.glass, -0.35, 1.0, 0, { sx: 1.25, sy: 0.85 }); // the cockpit in the bow of the horseshoe
    const nut = node('nut', 2.02, 0.95, 0); // a nut that hangs between the poles, held by nothing
    put(G.cyl(0.3, 0.3, 0.24, 6), X.brass, 0, 0, 0, { to: nut, rx: PI / 2 }); put(G.cyl(0.15, 0.15, 0.26, 12), M.black, 0, 0, 0, { to: nut, rx: PI / 2 });
    wheel(1.1, -1.08, 0.46, 0.34, true); wheel(1.1, 1.08, 0.46, 0.34, true); wheel(-1.15, -1.12, 0.5, 0.4, false); wheel(-1.15, 1.12, 0.5, 0.4, false);
    number(-1.45, 1.25, 0, 0.36);
  } else if (type === 'duck') {
    put(G.sph(1, 26), body, -0.25, 1.0, 0, { sx: 1.75, sy: 0.8, sz: 1.12 });
    put(G.cone(0.55, 1.1, 18), body, -1.85, 1.5, 0, { rz: 0.85, sz: 1.2 }); // tail
    put(G.sph(0.74, 24), body, 1.0, 2.0, 0); put(G.sph(0.62, 18), body, 0.75, 1.5, 0);
    put(G.sph(0.4, 18), X.orange, 1.72, 1.9, 0, { sx: 1.15, sy: 0.36, sz: 1 }); put(G.sph(0.34, 14), X.orange, 1.65, 1.76, 0, { sx: 1, sy: 0.3, sz: 0.85 });
    for (const z of [-1, 1]) { put(G.sph(0.15, 14), M.white, 1.42, 2.28, z * 0.42); put(G.sph(0.09, 12), X.eye, 1.52, 2.31, z * 0.47); }
    for (const z of [-1, 1]) {
      const w = node('wing', -0.2, 1.35, z * 0.88); w.userData.side = z;
      put(G.sph(1, 20), dark, -0.2, 0, z * 0.62, { to: w, sx: 0.85, sy: 0.13, sz: 0.85 }); put(G.sph(1, 16), body, -0.32, 0.02, z * 1.2, { to: w, sx: 0.6, sy: 0.1, sz: 0.62 });
    }
    put(G.cyl(0.09, 0.09, 2.2, 8), M.black, 0.95, 0.42, 0, { rx: PI / 2 }); put(G.cyl(0.09, 0.09, 2.2, 8), M.black, -1.15, 0.42, 0, { rx: PI / 2 });
    wheel(0.95, -1.12, 0.42, 0.34, true, X.orange); wheel(0.95, 1.12, 0.42, 0.34, true, X.orange); wheel(-1.15, -1.15, 0.46, 0.38, false, X.orange); wheel(-1.15, 1.15, 0.46, 0.38, false, X.orange);
    number(-0.55, 1.81, 0, 0.42);
  } else { // mouse
    const pts = [[0, -2.0], [0.62, -1.8], [1.02, -1.15], [1.08, -0.4], [0.9, 0.5], [0.52, 1.4], [0.2, 1.95], [0, 2.05]].map(([r, y]) => new THREE.Vector2(r, y));
    const g = new THREE.LatheGeometry(new THREE.SplineCurve(pts).getPoints(26).map((p) => new THREE.Vector2(Math.max(0, p.x), p.y)), 26); g.rotateZ(-PI / 2);
    put(g, body, 0, 0.86, 0, { sy: 0.92 }); put(G.box(3.1, 0.16, 1.7, 0.08), M.black, -0.2, 0.42, 0);
    put(G.tor(1.0, 0.04, PI * 2, 26), X.brass, -0.55, 0.86, 0, { ry: PI / 2, sy: 0.95 });
    put(G.sph(0.18, 14), X.pink, 2.05, 0.86, 0);
    for (const z of [-1, 1]) {
      put(G.cyl(0.56, 0.56, 0.1, 22), body, 0.62, 1.72, z * 0.62, { rz: PI / 2 - 0.25, ry: z * 0.35 }); put(G.cyl(0.4, 0.4, 0.12, 20), X.pink, 0.64, 1.72, z * 0.62, { rz: PI / 2 - 0.25, ry: z * 0.35 });
      put(G.sph(0.13, 12), X.eye, 1.42, 1.2, z * 0.36);
      for (const k of [-0.25, 0, 0.25]) put(G.cyl(0.015, 0.015, 0.75, 4), M.black, 1.85, 0.86 + k * 0.4, z * 0.42, { rx: PI / 2, ry: z * (0.25 + k) });
    }
    const key = node('key', -0.75, 1.86, 0);
    put(G.cyl(0.09, 0.09, 0.62, 10), X.brass, 0, 0.1, 0, { to: key }); for (const x of [-1, 1]) put(G.tor(0.27, 0.085, PI * 2, 18), X.brass, x * 0.31, 0.6, 0, { to: key });
    // the tail: a chain of links that swing after each other
    let at = node('tail', -1.95, 0.8, 0);
    for (let i = 0; i < 6; i++) { put(G.cyl(0.1 - i * 0.012, 0.115 - i * 0.012, 0.5, 8), X.tail, -0.22, 0, 0, { to: at, rz: PI / 2 }); if (i === 5) break; const n = new THREE.Group(); n.position.set(-0.42, 0, 0); at.add(n); nodes.tail.push(n); at = n; }
    wheel(1.0, -0.72, 0.36, 0.26, true, X.brass); wheel(1.0, 0.72, 0.36, 0.26, true, X.brass); wheel(-1.05, -0.95, 0.46, 0.32, false, X.brass); wheel(-1.05, 0.95, 0.46, 0.32, false, X.brass);
    number(0.05, 1.82, 0, 0.36, 0);
  }
  h.merge(tilt, (m) => m.material.polygonOffset);
  for (const list of Object.values(nodes)) for (const n of list) h.merge(n);
  return { root, tilt, wheels, shadow: h.shadow, body, nodes, toy: type };
}

// Called by syncCar() once the car stands where it is: model.nodes moved for the state it is in.
export function moveToy(model, car, t) {
  const N = model.nodes, sp = Math.min(1, car.speed / 45), last = model.toyT ?? t, dt = Math.min(0.1, Math.max(0, t - last));
  model.toyT = t;
  if (model.toy === 'mower') {
    const on = car.state === 'drive' ? 1 : 0, shake = Math.sin(t * 47 + car.index) * 0.012 * on;
    if (!car.airborne) { model.tilt.position.y = shake; model.tilt.rotation.x += Math.sin(t * 31 + car.index * 2) * 0.006 * on; }
    for (const d of N.driver || []) { d.rotation.x = -car.steerVis * 0.16 * sp; d.rotation.z = -0.06 + car.throttle * 0.05 + Math.sin(t * 9 + car.index) * 0.015 * sp; }
  } else if (model.toy === 'magnet') {
    for (const n of N.nut || []) { n.rotation.y += dt * (1.5 + car.speed * 0.25); n.position.y = 0.95 + Math.sin(t * 6 + car.index) * 0.07; n.position.z = Math.sin(t * 4.3 + car.index * 2) * 0.12 - car.steerVis * 0.25; }
  } else if (model.toy === 'duck') {
    const fly = car.airborne && car.state === 'drive' && car.y - (car.groundY ?? 0) > -99 && car.spec.glide ? 1 : 0, swim = car.spec.boat ? 1 : 0;
    model.fly = damp(model.fly ?? 0, fly, 9, dt); model.swim = damp(model.swim ?? 0, swim, 8, dt);
    const f = model.fly, flap = Math.sin(t * 7 + car.index) * 0.13 * f + (swim ? Math.sin(t * 15) * 0.05 : 0);
    for (const w of N.wing || []) {
      const s = w.userData.side ?? (w.userData.side = Math.sign(w.position.z) || 1);
      w.rotation.set(s * ((1 - f) * (model.fold ?? 1.32) - 0.12 * f - flap), 0, 0); w.scale.setScalar(1 + 0.75 * f);
    }
    for (const w of model.wheels) { w.y0 ??= w.pivot.position.y; w.pivot.position.y = w.y0 + 0.42 * Math.max(model.swim, f * 0.6); } // tucked up in the water and in the air
    if (!swim) model.tilt.position.y = 0;
    if (f > 0.05) model.tilt.rotation.x = -car.w * 0.32 * f; // leans into its turns like a bird
  } else if (model.toy === 'mouse') {
    for (const k of N.key || []) k.rotation.y -= dt * (car.state === 'drive' ? 1.2 + car.speed * 0.22 : 0);
    const tail = N.tail || [];
    for (let i = 0; i < tail.length; i++) { tail[i].rotation.y = Math.sin(t * (5 + 9 * sp) - i * 0.75 + car.index) * (0.1 + 0.05 * i) * (0.5 + sp) + car.w * 0.05; tail[i].rotation.z = i ? -0.05 : -0.1; }
    if (car.state === 'drive' && !car.airborne) model.tilt.position.y = Math.abs(Math.sin(t * 19 + car.index * 1.3)) * 0.05 * sp; // a tinny rattle
  }
}
