// Gudde Rutsch!: golden Boxemännercher to collect. Every table has twelve of them along the road, some on the racing
// line and some out wide or in harm's way. A human driver picks one up by driving through it; what has been found
// stays found (saved per table), so a table can be completed over several races. Found ones show small and pale.
import * as THREE from '../vendor/three.bundle.js';
import { storeKey } from './edition.js';
import { tmTools } from './worlds/timemachine-kit.js';
import { xmasTools } from './worlds/xmas-kit.js';
import { loadProps } from './props.js';

export const COLLECT_N = 12;
const KEY = storeKey('tabletop-turbo.collect.v1');
const bits = (m) => { let n = 0; for (let i = 0; i < COLLECT_N; i++) if (m & (1 << i)) n++; return n; };
export function loadCollected() {
  try { const r = JSON.parse(localStorage.getItem(KEY) || 'null'); return r && typeof r === 'object' ? r : {}; } catch (e) { return {}; }
}
export const collectedCount = (id, all = loadCollected()) => bits(all[id] || 0);
function save(id, mask) {
  const all = loadCollected();
  all[id] = (all[id] || 0) | mask;
  try { localStorage.setItem(KEY, JSON.stringify(all)); } catch (e) { /* storage unavailable */ }
}
// the little brioche man as an inline icon (menus and the in-race counter)
export const BOXE_SVG = '<svg class="boxe-ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.2a3.3 3.3 0 0 1 2.5 5.4l5 1.3a1.7 1.7 0 0 1-.8 3.3l-3.7-.8.6 3.2 2 5a1.8 1.8 0 0 1-3.3 1.4L12 16.4 9.7 21a1.8 1.8 0 0 1-3.3-1.4l2-5 .6-3.2-3.7.8a1.7 1.7 0 0 1-.8-3.3l5-1.3A3.3 3.3 0 0 1 12 2.2z"/></svg>';

// lateral positions across the road (fraction of the half width; + = right of the driving direction)
const LAT = [0, -0.55, 0.5, -0.25, 0.62, 0, -0.62, 0.3, 0.55, -0.4, 0.15, -0.5];
const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _p = new THREE.Vector3(), _s = new THREE.Vector3(), _c = new THREE.Color();
const UP = new THREE.Vector3(0, 1, 0), XAX = new THREE.Vector3(1, 0, 0), _q2 = new THREE.Quaternion();

export class Collect {
  constructor(game, labels = {}) {
    this.game = game;
    this.labels = { one: 'Boxemännchen', all: 'All {total} Boxemännercher!', ...labels };
    this.items = [];
    this.el = document.createElement('div');
    this.el.id = 'collect';
    this.el.hidden = true;
    document.querySelector('#hud').appendChild(this.el);
  }

  // place the twelve along the lap, keeping clear of obstacles and holes (called once the world is built)
  build() {
    const { kit, track, physics, def } = this.game;
    const hw = (def.track.width ?? 14) / 2, L = track.length, start = def.track.startS ?? 0;
    const blocked = (x, z) => {
      for (const c of physics.colliders) { if (!c.moverFn && (c.h ?? 1) > 0.5 && physics.circleVsCollider(x, z, 2.4, c)) return true; }
      for (const h of physics.holes) if (physics.inHole(h, x, z, 2.5)) return true;
      return !physics.insideBounds(x, z);
    };
    this.items = [];
    for (let i = 0; i < COLLECT_N; i++) {
      const s0 = start + (L * (i + 0.5)) / COLLECT_N;
      let spot = null;
      for (const ds of [0, 5, -5, 10, -10, 16, -16]) {
        for (const lat of [LAT[i], LAT[i] * 0.5, -LAT[i], 0]) {
          const p = track.place((((s0 + ds) % L) + L) % L, lat * (hw - 1.6));
          if (!blocked(p.x, p.z)) { spot = p; break; }
        }
        if (spot) break;
      }
      if (!spot) spot = track.place(s0 % L, 0);
      this.items.push({ x: spot.x, z: spot.z, y: physics.groundAt(spot.x, spot.z).g, pop: -1 });
    }
    // one mesh for the figures, one for the glow on the ground under each
    const TM = tmTools(kit), X = xmasTools(TM);
    const geo = TM.geoOf(X.boxemann(6, { sugar: false, glaze: 0xe8a028 }));
    geo.rotateZ(Math.PI / 2); // lying on its back with the head towards +x -> standing, facing +z
    geo.rotateY(Math.PI / 2);
    const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.35, metalness: 0.2, emissive: 0xb86a10, emissiveIntensity: 0.35 });
    this.mesh = new THREE.InstancedMesh(geo, mat, COLLECT_N);
    this.mesh.castShadow = true; this.mesh.frustumCulled = false;
    // a red ring with a gold rim on the ground under each: shows on pale paper and on dark felt alike
    const ring = new THREE.RingGeometry(2.0, 3.0, 32).rotateX(-Math.PI / 2), rc = [], pos = ring.attributes.position;
    for (let i = 0; i < pos.count; i++) { const rr = Math.hypot(pos.getX(i), pos.getZ(i)); if (rr > 2.5) rc.push(1, 0.82, 0.25); else rc.push(0.78, 0.13, 0.2); }
    ring.setAttribute('color', new THREE.Float32BufferAttribute(rc, 3));
    const glow = new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, opacity: 1, depthWrite: false, toneMapped: false });
    this.glow = new THREE.InstancedMesh(ring, glow, COLLECT_N);
    this.glow.frustumCulled = false; this.glow.renderOrder = 2;
    for (let i = 0; i < COLLECT_N; i++) { this.mesh.setColorAt(i, _c.set(0xffffff)); }
    kit.group.add(this.mesh, this.glow);
    // the figure made in Blender, once it is there: same material, its colours as a plain colour attribute
    if (!kit.simpleProps) loadProps('xmas').then((BL) => {
      if (!BL || !BL.has('boxegold') || this.mesh.material !== mat) return;
      const src = BL.mesh('boxegold').geometry, g = new THREE.BufferGeometry(), a = src.attributes.aCol, rgb = new Float32Array(a.count * 3);
      for (let i = 0; i < a.count; i++) { _c.setRGB(a.getX(i), a.getY(i), a.getZ(i), THREE.SRGBColorSpace); rgb.set([_c.r, _c.g, _c.b], i * 3); }
      g.setAttribute('position', src.attributes.position); g.setAttribute('normal', src.attributes.normal); g.setAttribute('color', new THREE.BufferAttribute(rgb, 3)); g.setIndex(src.index);
      this.mesh.geometry = g; geo.dispose();
    });
    this.reset();
  }

  // a new race: what was found in earlier races shows pale, the rest is there to pick up
  reset() {
    if (!this.mesh) return;
    this.had = loadCollected()[this.game.def.id] || 0;
    this.got = 0;
    this.items.forEach((it) => { it.pop = -1; });
    this.show();
    this.animate(this.game.time || 0);
  }
  get found() { return bits(this.had | this.got); }
  show() {
    const g = this.game, on = !!this.mesh && g.state !== 'attract' && g.cars.some((e) => e.human);
    this.el.hidden = !on;
    this.el.classList.toggle('below-tt', g.mode === 'tt');
    if (on) { this.el.innerHTML = `${BOXE_SVG}<b>${this.found}</b>/${COLLECT_N}`; this.el.classList.toggle('all', this.found === COLLECT_N); }
  }

  // fixed step: a human car touching one picks it up
  step() {
    const g = this.game;
    if (!this.mesh || g.state !== 'race') return;
    const mask = this.had | this.got;
    for (const e of g.cars) {
      if (!e.human || e.out || e.car.state !== 'drive') continue;
      const c = e.car;
      for (let i = 0; i < COLLECT_N; i++) {
        if (mask & (1 << i)) continue;
        const it = this.items[i], dx = c.x - it.x, dz = c.z - it.z;
        if (dx * dx + dz * dz > 11 || c.y - it.y > 3.5) continue;
        this.got |= 1 << i;
        it.pop = g.time;
        save(g.def.id, 1 << i);
        const n = this.found, all = n === COLLECT_N;
        g.sound.tone(1320, 0.08, { type: 'triangle', vol: 0.13 });
        g.sound.tone(1760, 0.14, { type: 'triangle', vol: 0.13, when: 0.07 });
        if (all) { g.sound.newBest(); g.hud.flash(this.labels.all.replace('{total}', COLLECT_N), '#ffd84a'); }
        else g.hud.flash(`${this.labels.one} ${n}/${COLLECT_N}`, e.color.hex);
        this.show();
        return;
      }
    }
  }

  // spin and bob; a picked one jumps and shrinks, found ones stay small and pale
  animate(time) {
    if (!this.mesh) return;
    const mask = this.had | this.got, hide = this.game.state === 'attract';
    for (let i = 0; i < COLLECT_N; i++) {
      const it = this.items[i], taken = !!(mask & (1 << i)), since = it.pop >= 0 ? time - it.pop : 9;
      let s = taken ? 0.45 : 1, lift = 0;
      if (since < 0.5) { const k = since / 0.5; s = 1.5 - 1.05 * k; lift = 5 * k * (1.4 - k); }
      if (hide) s = 0.0001;
      // leaning back towards the game camera so it reads as a little man, wobbling from side to side
      _q.setFromAxisAngle(UP, taken ? 0 : Math.sin(time * 2.6 + i * 1.3) * 0.5).multiply(_q2.setFromAxisAngle(XAX, -0.8));
      _p.set(it.x, it.y + (taken ? 0.6 : 1.6) + lift + (taken ? 0 : Math.sin(time * 3 + i) * 0.3), it.z + (taken ? 0 : 1.2));
      this.mesh.setMatrixAt(i, _m.compose(_p, _q, _s.set(s, s, s)));
      this.mesh.setColorAt(i, taken && since >= 0.5 ? _c.setRGB(0.55, 0.55, 0.6) : _c.setRGB(1, 1, 1));
      const gs = taken || hide ? 0.0001 : 1 + 0.12 * Math.sin(time * 4 + i);
      _q.identity(); _p.set(it.x, it.y + 0.42, it.z);
      this.glow.setMatrixAt(i, _m.compose(_p, _q, _s.set(gs, 1, gs)));
    }
    this.mesh.instanceMatrix.needsUpdate = true; this.glow.instanceMatrix.needsUpdate = true;
    this.mesh.instanceColor.needsUpdate = true;
  }

  clear() { this.mesh = null; this.glow = null; this.items = []; this.el.hidden = true; }
}
