// World: Kinnekswiss on Ice (Gudde Rutsch!, Wantermaart Cup 2 of 4). The Wanterpark rink in the municipal park, built
// on a mirror tray: a lane of cleared ice between banks of powder snow, raced by toy hovercraft that never stop
// sliding. Three skater figurines circle across the east bend, an ice resurfacer trundles round the lap on the right
// of the lane, slush puddles drag at the skirts and the giant lit heart of the park spans the west straight. Chalets,
// lit fir trees, the bandstand, skate-rental benches and the children's penguin skating aids (push them!) stand about.
import { tmTools, mod, cueOK } from './timemachine-kit.js';
import { xmasTools } from './xmas-kit.js';

const TRACK = [
  [-120, 78], [-50, 88], [30, 86], [100, 70], [140, 36], [144, -8], [122, -46], [82, -68], [36, -66], [6, -42], [-2, -6],
  [-26, 22], [-62, 26], [-90, 6], [-100, -28], [-96, -64], [-116, -92], [-146, -84], [-160, -50], [-160, 0], [-150, 46],
];
const W = 16, PI = Math.PI, TAU = PI * 2, START = 40;
const TB = { w: 372, d: 252 };
// the skaters' circle across the east bend
const SK = { x: 126, z: -6, R: 22, n: 3, period: 15 };
const skPos = (k, t) => { const a = (t / SK.period) * TAU + (k * TAU) / SK.n; return [SK.x + Math.cos(a) * SK.R, SK.z + Math.sin(a) * SK.R, a]; };
// the ice resurfacer: round the lap on the right of the lane
const ZAM = { off: 4.6, speed: 9, s0: 420, hw: 4.2, hd: 2.3 };

let A = null;

export default {
  id: 'kinnekswiss',
  name: 'Kinnekswiss on Ice',
  blurb: 'Hovercraft on the park ice rink: skaters crossing, an ice machine on its rounds, and no grip at all.',
  vehicle: 'hover',
  seed: 521,
  snow: true,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -TB.w / 2, maxX: TB.w / 2, minZ: -TB.d / 2, maxZ: TB.d / 2 },
  fallOffEdges: false,
  floorY: 0,
  offCourse: 18,
  offroad: { kind: 'slow', margin: 1.5 },
  skidColor: 0x9ab8cc,
  dustColor: 0xf4f9ff,
  headlights: { intensity: 30, distance: 42, angle: 0.6, color: 0xfff0d8 },
  dust: {
    normal: { color: 0xe6f2fb, size: 0.8, life: 0.45, up: 1.4, grav: 5, alpha: 0.3, grow: 1.8, rate: 0.5 },
    slow: { color: 0xffffff, size: 1.1, life: 0.6, up: 3, grav: 7, alpha: 0.75, grow: 2.2, rate: 1.6 },
    sticky: { color: 0xa9bccb, size: 0.7, life: 0.4, up: 2.2, grav: 20, alpha: 0.8, grow: 1, rate: 1.4 },
  },
  lighting: {
    sunDir: [-0.75, 0.55, 0.35], sunColor: 0xffd9b0, sunIntensity: 2.3,
    hemiSky: 0x8fa6e0, hemiGround: 0x5a5a7a, hemiIntensity: 0.55,
    envIntensity: 0.45, exposure: 0.9, background: 0x1a2440, shadowRadius: 2.6,
  },
  noGrid(track) {
    const L = track.length, out = [], zs = A ? A.zamS : ZAM.s0;
    for (const z of [8, -20]) { const s = track.nearest(143, z).s; out.push([s - 22, s + 10]); }
    out.push([(zs - 16 + L) % L, (zs + 46) % L]);
    return out;
  },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, geoOf, startLine, edges, sAt } = TM;
    const X = xmasTools(TM);
    A = { haz: [], skaters: [], zam: null, zamS: ZAM.s0, lights: [], prevLap: 0 };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.85, vertexColors: true });
    const plain = K.std({ color: 0xffffff, roughness: 0.9 });
    const lit = K.std({ color: 0xffffff, roughness: 0.6, vertexColors: true, emissive: 0xffc070, emissiveIntensity: 0.35 });

    // ---------------- the tray: powder snow to its mirrored rim ----------------
    {
      const sn = TX.mottledTextures({ size: 512, a: 0xe9f0fa, b: 0xcfdcee, seed: 3, period: 26, bump: 2.2 });
      for (const t of Object.values(sn)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(7, 5); }
      K.mesh(new T.PlaneGeometry(TB.w, TB.d), K.std({ map: sn.map, normalMap: sn.normalMap, normalScale: new T.Vector2(0.8, 0.8), roughness: 0.95 }), 0, 0, 0, { rx: -PI / 2, cast: false });
      const rim = K.metal(0xd8dee6, 0.18);
      for (const [x, z, w, d] of [[0, -TB.d / 2 - 2, TB.w + 8, 4], [0, TB.d / 2 + 2, TB.w + 8, 4], [-TB.w / 2 - 2, 0, 4, TB.d], [TB.w / 2 + 2, 0, 4, TB.d]]) {
        K.mesh(new T.BoxGeometry(w, 5, d), rim, x, 2.5, z);
        K.box(x, z, w / 2, d / 2, 0, 5);
      }
      // the table the tray stands on shows beyond the rim
      K.mesh(new T.PlaneGeometry(TB.w + 160, TB.d + 160), K.std({ color: 0x4a3222, roughness: 0.7 }), 0, -0.3, 0, { rx: -PI / 2, cast: false });
    }

    // ---------------- the lane: cleared ice, skate-scratched, with hockey lines ----------------
    {
      const c = TX.makeCanvas(256, 512), g = c.getContext('2d'), rr = K.rng(8);
      const gr = g.createLinearGradient(0, 0, 256, 0); gr.addColorStop(0, '#8fc4e6'); gr.addColorStop(0.5, '#b4dcf4'); gr.addColorStop(1, '#8fc4e6');
      g.fillStyle = gr; g.fillRect(0, 0, 256, 512);
      g.strokeStyle = 'rgba(255,255,255,0.55)'; g.lineWidth = 1;
      for (let i = 0; i < 70; i++) { g.beginPath(); const x = rr() * 256, y = rr() * 512; g.moveTo(x, y); g.bezierCurveTo(x + rr() * 80 - 40, y + rr() * 90, x + rr() * 80 - 40, y + rr() * 120, x + rr() * 60 - 30, y + 140 + rr() * 60); g.stroke(); }
      const ice = K.phys({ map: TX.toTexture(c), roughness: 0.12, metalness: 0.1, clearcoat: 1, clearcoatRoughness: 0.08 });
      K.ribbon({ mat: ice, y: 0.06, vScale: 26 });
      const ln = TX.makeCanvas(16, 64), lg = ln.getContext('2d'); lg.fillStyle = '#d8283a'; lg.fillRect(0, 0, 16, 64);
      for (const sd of [-1, 1]) K.ribbon({ mat: K.std({ map: TX.toTexture(ln), roughness: 0.4 }), width: 0.7, y: 0.08, vScale: 8, offset: sd * (W / 2 - 1.4) });
      // banks of shovelled snow along both edges
      edges(new T.SphereGeometry(1, 10, 6, 0, TAU, 0, PI / 2), plain, 2.6, 0.9, (p) => ({ x: p.x + r.range(-0.4, 0.4), y: 0, z: p.z + r.range(-0.4, 0.4), ry: r() * 6, s: r.range(1.1, 1.9), sy: r.range(0.5, 0.9), color: 0xffffff }), { cast: false });
      startLine(START, 0.09, '#1d2a4a', '#ffffff');
      // blue face-off circles painted under the ice at two spots
      for (const [x, z] of [[-12, 86], [60, -70]]) { const s = sAt(x, z), p = track.at(s); K.mesh(new T.RingGeometry(4.4, 5, 40), K.std({ color: 0x2a6ab8, roughness: 0.3, transparent: true, opacity: 0.7, depthWrite: false }), p.x, 0.085, p.z, { rx: -PI / 2, cast: false }); }
    }

    // ---------------- slush puddles (sticky) ----------------
    for (const [x, z, lat, rad, ang] of [[-56, 26, -3.5, 5, 0.3], [84, -68, 3.5, 5.4, 0.1], [-158, -24, -3, 4.6, 1.5]]) {
      const p = track.place(sAt(x, z), lat);
      const sp = K.spill(p.x, p.z, rad, K.liquid(0x9fb4c6, { roughness: 0.25, transparent: true, opacity: 0.85 }), { lump: 0.5, stretch: 1.6, angle: ang, thick: 0.1, y: 0.09 });
      K.surface('sticky', { poly: sp.poly });
    }

    // ---------------- the skaters crossing the east bend ----------------
    {
      const skater = (coat, hat) => [
        P(G.cap(0.5, 1.8, 6), 0x2c3550, -0.45, 1.5, 0), P(G.cap(0.5, 1.8, 6), 0x2c3550, 0.45, 1.5, 0),
        P(G.box(0.3, 0.25, 1.9), 0xd8dee6, -0.45, 0.15, 0.2), P(G.box(0.3, 0.25, 1.9), 0xd8dee6, 0.45, 0.15, 0.2),
        P(G.cyl(0.9, 1.25, 2.6, 10), coat, 0, 4, 0), P(G.sph(0.82, 10), 0xf1c7a4, 0, 5.9, 0), P(G.sph(0.88, 10), hat, 0, 6.3, 0, { sy: 0.6 }), P(G.sph(0.3, 6), 0xffffff, 0, 7, 0),
        P(G.cap(0.32, 1.9, 6), coat, -1.5, 4.5, 0, { rz: 1.1 }), P(G.cap(0.32, 1.9, 6), coat, 1.5, 4.5, 0, { rz: -1.1 }),
        P(G.box(0.3, 0.5, 2.4), 0xc8283a, 0, 5.1, -0.6),
      ];
      const cols = [[0xc8283a, 0xf2d24a], [0x2f6fe0, 0xc8283a], [0x1f8a5b, 0xf6f2ea]];
      for (let k = 0; k < SK.n; k++) {
        const m = toy(skater(...cols[k]), paint, 0, 0, 0, 0, { scale: 0.85 });
        const sh = K.contact(0, 0, 1.8, 1.8, 0.4, 0, 0.1);
        A.skaters.push({ m, sh });
        K.mover({ type: 'circle', r: 1.5, h: 6 }, (t) => { const [x, z] = skPos(k, t); return { x, z }; });
      }
      // the groove they have skated into the snow, and the hazard for the computer drivers
      K.mesh(new T.RingGeometry(SK.R - 1.3, SK.R + 1.3, 64), K.phys({ color: 0xc4e0f2, roughness: 0.15, clearcoat: 1 }), SK.x, 0.04, SK.z, { rx: -PI / 2, cast: false });
      for (const z of [8, -20]) {
        const s = sAt(143, z), p = track.at(s);
        A.haz.push({ s, lo: -W / 2, hi: W / 2, warn: 'Skaters crossing', busy: (t) => { for (let k = 0; k < SK.n; k++) { const [x, zz] = skPos(k, t); if (Math.hypot(x - p.x, zz - p.z) < W / 2 + 3) return true; } return false; } });
      }
    }

    // ---------------- the ice resurfacer on its rounds ----------------
    {
      const z = toy([
        P(G.rbox(8.4, 3.4, 4.6, 0.8), 0x2f6fe0, 0, 2.3, 0), P(G.rbox(4.6, 2.6, 4.4, 0.8), 0xf6f2ea, -1.2, 4.9, 0), P(G.box(1.6, 1.4, 3.4), 0x9ccbe8, 0.9, 5.2, 0),
        P(G.box(1.2, 0.8, 5.2), 0x3a3a40, -4.6, 0.6, 0), P(G.cyl(0.5, 0.5, 2.2, 8), 0xe8b93a, 3.2, 4.6, 0),
        ...[-2.6, 2.6].flatMap((x) => [-2, 2].map((zz) => P(G.cyl(1, 1, 0.9, 12), 0x1d1d1d, x, 1, zz, { rx: PI / 2 }))),
        P(G.sph(0.5, 8), 0xffe9a8, 4.2, 2.6, 1.4), P(G.sph(0.5, 8), 0xffe9a8, 4.2, 2.6, -1.4),
      ], paint);
      const lamp = K.mesh(new T.SphereGeometry(0.55, 10, 8), K.std({ color: 0x6a4a10, emissive: 0xffa21a, emissiveIntensity: 2, roughness: 0.4 }), 0, 0, 0, { cast: false });
      const sh = K.contact(0, 0, 5.4, 3.2, 0.4, 0, 0.1);
      A.zam = { m: z, lamp, sh };
      const L = track.length;
      A.zamAt = (t) => { const s = (ZAM.s0 + ZAM.speed * t) % L, p = track.place(s, ZAM.off); return { s, x: p.x, z: p.z, angle: p.angle }; };
      K.mover({ type: 'box', hw: ZAM.hw, hd: ZAM.hd, h: 6 }, (t) => { const p = A.zamAt(t); return { x: p.x, z: p.z, angle: p.angle }; });
      A.zamHaz = { s: ZAM.s0, lo: ZAM.off - ZAM.hd - 0.6, hi: W / 2, warn: 'Ice machine ahead', busy: () => true };
      A.haz.push(A.zamHaz);
    }

    // ---------------- the park's giant heart over the west straight (it faces the camera there) ----------------
    {
      const s = sAt(-160, 6), p = track.at(s), nx = -Math.sin(p.angle), nz = Math.cos(p.angle), half = W / 2 + 2.5, bulbs = [];
      for (const sd of [-1, 1]) { const x = p.x + nx * sd * half, z = p.z + nz * sd * half; toy([P(G.cyl(0.5, 0.7, 9, 8), 0x8a1a22, 0, 4.5, 0)], paint, x, 0, z); K.circle(x, z, 0.9, 9); }
      for (let i = 0; i < 46; i++) {
        const a = (i / 46) * TAU, hx = 16 * Math.sin(a) ** 3, hy = 13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a);
        const u = (hx / 16) * half * 1.02, y = 15.5 + hy * 0.62;
        if (y < 8.6) continue;
        bulbs.push([p.x + nx * u, y, p.z + nz * u]);
      }
      A.lights.push(X.fairyLights(K, [...bulbs, bulbs[0]], 1.5, [0xff4a6a, 0xff8aa0, 0xffd0d8]));
    }

    // ---------------- the Wanterpark around the rink ----------------
    {
      const spots = [[-150, -112, 0.1, 0xc8283a], [-96, -112, -0.05, 0x1f8a5b], [-20, -112, 0.05, 0xe8b93a], [60, -112, -0.08, 0xc8283a], [120, -112, 0.06, 0x2f6fe0], [-60, -30, 0.3, 0x1f8a5b], [-128, -14, 1.5, 0xe8b93a]];
      for (const [x, z, a, col] of spots) {
        if (!X.clear(K, x, z, 9)) continue;
        toy(X.chalet(17, 11, 8, col), lit, x, 0, z, a);
        K.box(x, z, 8.5, 5.5, a, 12); K.contact(x, z, 11, 8, 0.35, a);
      }
      // lit fir trees
      for (const [x, z, h] of [[40, 16, 22], [-126, 44, 18], [90, 20, 18], [160, 84, 16], [-168, -108, 16], [100, -18, 14], [20, -96, 15]]) {
        if (!X.clear(K, x, z, 7)) continue;
        toy(X.fir(h), matte, x, 0, z);
        A.lights.push(X.firLights(K, x, z, h));
        K.circle(x, z, 1.6 * (h / 18), h); K.contact(x, z, 7 * (h / 18), 7 * (h / 18), 0.3);
      }
      // the bandstand in the middle of the east loop, with a brass band of three
      const bx = 62, bz = 24;
      if (X.clear(K, bx, bz, 11)) {
        toy([P(G.cyl(10, 10.6, 2, 8), 0xe8e0d0, 0, 1, 0), ...[...Array(8)].map((_, i) => P(G.cyl(0.4, 0.4, 9, 6), 0xf6f2ea, Math.cos(i * PI / 4 + PI / 8) * 9, 6.5, Math.sin(i * PI / 4 + PI / 8) * 9)), P(G.cone(11.5, 5, 8), 0x1f6a5a, 0, 13.5, 0), P(G.cone(8.6, 3.2, 8), 0xf4f9ff, 0, 15, 0), P(G.sph(0.8, 8), 0xe8b93a, 0, 16.8, 0)], matte, bx, 0, bz);
        K.circle(bx, bz, 10.6, 12); K.contact(bx, bz, 12.5, 12.5, 0.4);
      }
      // benches with rental skates, and a sign
      for (const [x, z, a] of [[-40, 50, 0.2], [16, 52, -0.1], [-128, 90, 0.5]]) {
        if (!X.clear(K, x, z, 5)) continue;
        toy([P(G.box(9, 0.5, 2.6), 0x8a5a32, 0, 2, 0), P(G.box(0.6, 2, 2.4), 0x3a3a40, -3.6, 1, 0), P(G.box(0.6, 2, 2.4), 0x3a3a40, 3.6, 1, 0), P(G.rbox(1.2, 1.4, 2, 0.3), 0xf6f2ea, -1.6, 3, 0), P(G.rbox(1.2, 1.4, 2, 0.3), 0xf6f2ea, 0.2, 3, 0.2), P(G.rbox(1.2, 1.4, 2, 0.3), 0xc8283a, 2, 3, -0.1)], matte, x, 0, z, a);
        K.box(x, z, 4.6, 1.4, a, 3);
      }
      TM.flat(-6, 108, 44, 9, (g, w, h) => {
        g.fillStyle = '#14233a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#ffd84a'; g.lineWidth = h * 0.06; g.strokeRect(h * 0.08, h * 0.08, w - h * 0.16, h * 0.84);
        g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.58)}px "Lilita One", sans-serif`; g.fillText('WANTERPARK · KINNEKSWISS', w / 2, h * 0.54, w * 0.92);
      }, { y: 0.05, px: 1024 });
      X.snowfall(K, [-180, 180, -122, 122], { flakes: 0, heaps: 150, margin: 3 });
    }

    // ---------------- the children's penguin skating aids: push them about ----------------
    {
      const peng = () => { const g = geoOf([P(G.sph(1.5, 12), 0x1d2430, 0, 2.2, 0, { sy: 1.5 }), P(G.sph(1.15, 10), 0xf6f2ea, 0, 2, 0.75, { sy: 1.35, sz: 0.7 }), P(G.cone(0.4, 0.9, 6), 0xf2a23a, 0, 3.4, 1.5, { rx: PI / 2 }), P(G.sph(0.18, 5), 0xffffff, -0.5, 3.8, 1.2), P(G.sph(0.18, 5), 0xffffff, 0.5, 3.8, 1.2), P(G.box(2.6, 0.3, 0.5), 0xc8283a, 0, 3.0, -1.5), P(G.sph(0.7, 6), 0xf2a23a, -0.7, 0.2, 0.6, { sy: 0.3 }), P(G.sph(0.7, 6), 0xf2a23a, 0.7, 0.2, 0.6, { sy: 0.3 })]); return new T.Mesh(g, paint); };
      for (const [x, z] of [[-90, 84], [0, 90], [112, 58], [130, -40], [20, -58], [-14, 14], [-98, -50], [-156, 20]]) {
        const p = track.place(sAt(x, z), r.range(-5, 5)), m = K.add(peng());
        K.physics.addDynamic({ x: p.x, z: p.z, r: 1.6, m: 0.6, h: 4.5, mesh: m, slide: true, friction: 2.2, baseY: 0 });
      }
    }
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.zamAt) return;
    const z = A.zamAt(time);
    A.zamS = z.s; A.zamHaz.s = z.s;
    // a beep from the machine now and then
    const b = Math.floor(time / 6);
    if (b !== A.prevLap) { A.prevLap = b; if (cueOK(game)) game.sound.cue('toot', { x: z.x, z: z.z, game, vol: 0.6 }); }
    for (const h of A.haz) if (h !== A.zamHaz && h.busy(time)) for (const e of game.cars) { const d = (((h.s - e.trackS) % game.track.length) + game.track.length) % game.track.length; if (d < 28 && d > 0) e.holdT = 0.25; }
    void mod;
  },

  animate(time) {
    if (!A || !A.zam) return;
    A.skaters.forEach((sk, k) => {
      const [x, z, a] = skPos(k, time);
      sk.m.position.set(x, 0.05, z); sk.m.rotation.y = -a - PI / 2 + PI / 2; sk.m.rotation.z = Math.sin(time * 3 + k) * 0.12;
      sk.sh.position.set(x, 0.1, z);
    });
    const z = A.zamAt(time);
    A.zam.m.position.set(z.x, 0.05, z.z); A.zam.m.rotation.y = -z.angle;
    A.zam.sh.position.set(z.x, 0.1, z.z);
    A.zam.lamp.position.set(z.x, 6.9, z.z); A.zam.lamp.material.emissiveIntensity = Math.floor(time * 3) % 2 ? 2.4 : 0.4;
    for (const l of A.lights) l.twinkle(time);
  },
};
