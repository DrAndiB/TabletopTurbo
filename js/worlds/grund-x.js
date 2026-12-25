// World: Grund Prix in winter dress (Gudde Rutsch!, Chrëschtdag Cup 1 of 4). The model-maker has sifted flock snow
// over the diorama of Grund and Clausen (grund.js): a white sheet over the valley floor, the plateau and the gentle
// slopes (the rock faces, the road and the Alzette stay clear), snow on every roof, fairy lights along the parapets
// of the three bridges and strung across the Rives de Clausen, a lit fir in the Neimënster cloister and more on the
// squares, snowmen, and three patches of black ice on the setts. Track, road-train and railcar are the original's.
import base, { grundInfo } from './grund.js';
import { loadProps } from '../props.js';
import { pour, joined } from '../liquids.js';
import { tmTools, ss } from './timemachine-kit.js';
import { xmasTools } from './xmas-kit.js';

const PI = Math.PI;
let A = null;

export default {
  ...base,
  id: 'grund-x',
  name: 'Grund Prix',
  blurb: 'Snow on the roofs of Grund and Clausen, lights on the bridges and black ice on the setts.',
  sound: 'grund',
  snow: true,
  seed: base.seed + 100,
  lighting: {
    ...base.lighting,
    sunDir: [-0.72, 0.62, 0.3], sunColor: 0xffdcb8, sunIntensity: 2.5,
    hemiSky: 0xc8d8f2, hemiGround: 0x6a6a7a, hemiIntensity: 0.7,
    exposure: 1.0, background: 0x1c1c26,
  },
  dust: { ...base.dust, slick: { color: 0xdaf0ff, size: 0.6, life: 0.45, up: 3, grav: 26, alpha: 0.6, grow: 1, rate: 1.6 } },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; if (base.unload) base.unload(); },

  async build(K, settings) {
    await base.build(K, settings);
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K), X = xmasTools(TM);
    const { G, P, toy } = TM;
    const I = grundInfo(), b = base.bounds, W = base.track.width, S = I.S;
    const gy = I.gy, roadD = I.roadD, inRiver = I.inRiver;
    const BL = K.simpleProps ? null : await loadProps('winter xmas', K.group); // objects made in Blender
    TM.use(BL);
    if (BL) await X.snowOn(K, 0.85, 'grund', ['gluebrush']);
    A = { lights: [] };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true });
    const snowMat = K.std({ color: 0xf6f9ff, roughness: 0.95 });

    // ---------------- the snow sheet: the terrain's own grid lifted a hair, see-through where snow would not lie ----------------
    {
      const NX = 222, NZ = 138, w = b.maxX - b.minX, d = b.maxZ - b.minZ;
      const geo = new T.PlaneGeometry(w, d, NX, NZ).rotateX(-PI / 2), pos = geo.attributes.position;
      for (let i = 0; i < pos.count; i++) pos.setY(i, gy(pos.getX(i), pos.getZ(i)) + 0.14);
      geo.computeVertexNormals();
      const PX = 3, cw = Math.round(w * PX), ch = Math.round(d * PX), c = TX.makeCanvas(cw, ch), g = c.getContext('2d'), img = g.createImageData(cw, ch), rr = K.rng(77);
      const noise = new Float32Array(64 * 64).map(() => rr());
      const nz = (x, z, f) => { const u = x * f, v = z * f, i = Math.floor(u), j = Math.floor(v), a = u - i, c2 = v - j, at = (p, q) => noise[((q & 63) << 6) | (p & 63)]; return (at(i, j) * (1 - a) + at(i + 1, j) * a) * (1 - c2) + (at(i, j + 1) * (1 - a) + at(i + 1, j + 1) * a) * c2; };
      // the climb (ramps, landing, Wenzel wall) has masonry of its own: no sheet there
      const climb = (x, z) => (x > 1 && x < 47 && z > -15 && z < 43) || (x > 75 && x < 95 && z > 3 && z < 43) || (x > 20 && x < 28 && z > 6);
      const PL = I.PL, rim = (x, z) => Math.min(Math.abs(x - PL.x0), Math.abs(x - PL.x1), Math.abs(z - PL.z0)) < 2.2 && x > PL.x0 - 3 && x < PL.x1 + 3 && z > PL.z0 - 3;
      for (let j = 0; j < ch; j++) for (let i = 0; i < cw; i++) {
        const x = b.minX + (i + 0.5) / PX, z = b.minZ + (j + 0.5) / PX;
        let a = BL ? ss(0.1, 1.5, roadD(x, z) + 1.6 * (nz(x, z, 0.21) - 0.5)) : ss(1.6, 3.4, roadD(x, z));
        if (a > 0 && (inRiver(x, z, 2.4) || climb(x, z) || rim(x, z))) a = 0;
        if (a > 0) {
          const h = gy(x, z), sl = Math.hypot(gy(x + 1, z) - h, gy(x, z + 1) - h);
          a *= 1 - ss(0.45, 1.0, sl);
          a *= 0.55 + 0.45 * ss(0.25, 0.6, nz(x, z, 0.09) * 0.6 + nz(x, z, 0.31) * 0.4);
          a *= ss(0, 3, Math.min(x - b.minX, b.maxX - x, z - b.minZ, b.maxZ - z));
        }
        const k = (j * cw + i) * 4, sh = 238 + 14 * nz(x, z, 0.5);
        img.data[k] = sh; img.data[k + 1] = sh + 3; img.data[k + 2] = 255; img.data[k + 3] = Math.round(a * 240);
      }
      g.putImageData(img, 0, 0);
      const sheet = K.mesh(geo, K.std({ map: TX.toTexture(c, { wrap: false }), transparent: true, roughness: 0.95, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }), (b.minX + b.maxX) / 2, 0, (b.minZ + b.maxZ) / 2, { cast: false });
      sheet.renderOrder = 1;
    }

    // ---------------- snow on every roof ----------------
    {
      const parts = [], m4 = new T.Matrix4(), q = new T.Quaternion(), e3 = new T.Euler(), v = new T.Vector3(), one = new T.Vector3(1, 1, 1);
      const xf = (geo, o) => geo.applyMatrix4(m4.compose(v.set(o.x || 0, o.y || 0, o.z || 0), q.setFromEuler(e3.set(o.rx || 0, o.ry || 0, 0, 'YXZ')), one));
      for (const h of I.roofs) {
        const slope = Math.hypot(h.hd + h.over, (h.rise * (h.hd + h.over)) / h.hd), pitch = Math.atan2(h.rise, h.hd), mid = (h.hd + h.over) / 2;
        for (const e of [-1, 1]) {
          const geo = new T.BoxGeometry(h.len + h.over * 2 - 0.3, 0.34, slope - 0.5);
          xf(geo, { rx: e * pitch });
          xf(geo, { z: e * mid, y: h.wall + h.rise - h.rise * (mid / h.hd) + 0.42 });
          parts.push(xf(geo, { x: h.x, y: h.base, z: h.z, ry: h.ry }));
        }
      }
      if (parts.length && !BL) K.mesh(K.BufferGeometryUtils.mergeGeometries(parts), snowMat, 0, 0, 0);
    }

    // a spot on open, level ground: off the road and the river, clear of everything solid
    const open = (x, z, rad) => X.clear(K, x, z, rad) && !inRiver(x, z, rad + 2) && Math.abs(gy(x + rad, z) - gy(x - rad, z)) < 0.8 && Math.abs(gy(x, z + rad) - gy(x, z - rad)) < 0.8;

    // ---------------- lit firs: one in the Neimënster cloister, more on open ground ----------------
    {
      const lit = [], firAt = (x, z, h, n) => {
        lit.push([x, z, h * 0.42 + 1.8]);
        const y = Math.max(0, gy(x, z));
        toy(X.fir(h), matte, x, y, z);
        const L = X.firLights(K, x, z, h, n, [0xffd27a, 0xffe9a8, 0xffb84a, 0xff6a4a]);
        L.bulbs.position.y = y; L.star.position.y += y;
        A.lights.push(L);
        K.circle(x, z, h * 0.12, y + h); K.contact(x, z, h * 0.42, h * 0.42, 0.4);
      };
      if (I.cloister) firAt(I.cloister[0], I.cloister[1], 11, 34);
      let n = 0;
      for (const [x, z, h] of [[60, 86, 10], [-104, 54, 9], [-20, 30], [116, -84, 8], [-66, -84, 8], [64, 20], [-150, 90], [150, 80, 9], [-30, 96], [124, 14], [-110, -20]]) {
        if (n >= 6 || !open(x, z, 4.2)) continue;
        firAt(x, z, h || 8, 26); n++;
      }
      if (BL) await X.weed(K, lit, 'grund', ['far1', 'far2', 'tree1', 'tree2', 'tree3']);
    }

    // ---------------- fairy lights: along the parapets of the three bridges, and strung across the Rives ----------------
    {
      for (const sb of [S.br1, S.br2, S.br3]) for (const side of [-1, 1]) {
        const pts = [];
        for (let t = -10.5; t <= 10.5; t += 3) { const p = track.place(sb + t, side * (W / 2 + 0.9)); pts.push([p.x, 2.0 - 0.25 * Math.cos((t / 10.5) * PI * 3.5), p.z]); }
        A.lights.push(X.fairyLights(K, pts, 1.7));
      }
      const poles = [], a = Math.min(S.rivesA, S.rivesB), e = Math.max(S.rivesA, S.rivesB);
      for (let s = a + 6, k = 0; s < e - 14; s += 13, k++) {
        const p0 = track.place(s, -(W / 2 + 2.4)), p1 = track.place(s + 9, W / 2 + 2.4), pts = [];
        for (let i = 0; i <= 6; i++) { const f = i / 6; pts.push([p0.x + (p1.x - p0.x) * f, 7.4 - 1.5 * 4 * f * (1 - f), p0.z + (p1.z - p0.z) * f]); }
        A.lights.push(X.fairyLights(K, pts, 1.9, k % 2 ? [0xffd27a, 0xffe9a8] : [0xffd27a, 0xff6a4a, 0x7ad0ff, 0x9dff7a]));
        for (const p of [p0, p1]) if (BL) poles.push({ x: p.x, z: p.z }); else toy([P(G.cyl(0.14, 0.18, 7.4, 6), 0x2a3a30, 0, 3.7, 0)], matte, p.x, 0, p.z);
      }
      if (BL) BL.many('lightpole', poles, { cell: 0 });
    }

    // ---------------- black ice on the setts (slick) ----------------
    for (const [s, lat, rad, ang] of [[S.start + 46, 2.2, 3.6, 0.2], [S.rivesA + 30, -2, 3.8, 0.1], [S.br3 - 34, 1.5, 3.4, 1.2]]) {
      const p = track.place(s, lat);
      const sp = K.spill(p.x, p.z, rad, K.phys({ color: 0x9fc4de, roughness: 0.05, metalness: 0.1, clearcoat: 1, clearcoatRoughness: 0.05, transparent: true, opacity: 0.6 }), { lump: 0.5, stretch: 1.7, angle: ang - p.angle, thick: 0.05, y: 0.1 });
      K.surface('slick', { poly: sp.poly });
      if (BL) { sp.mesh.removeFromParent(); pour(K, [{ poly: joined([sp.poly], p.x, p.z, 90, 0), x: p.x, z: p.z, y: 0.09, h: 0.14, near: true }], 'water', { look: 'melt', envMapIntensity: 1.2 }); }
    }

    // ---------------- snowmen, and a sledge left on the plateau ----------------
    {
      const snowman = (k = 1) => [P(G.sph(1.2 * k, 12), 0xf6f9ff, 0, 1.0 * k, 0), P(G.sph(0.9 * k, 12), 0xf6f9ff, 0, 2.5 * k, 0), P(G.sph(0.62 * k, 10), 0xf6f9ff, 0, 3.7 * k, 0),
        P(G.cone(0.14 * k, 0.7 * k, 6), 0xf28a1c, 0, 3.7 * k, 0.75 * k, { rx: PI / 2 }), P(G.cyl(0.5 * k, 0.5 * k, 0.6 * k, 10), 0x1d1d1d, 0, 4.5 * k, 0), P(G.cyl(0.75 * k, 0.75 * k, 0.1 * k, 10), 0x1d1d1d, 0, 4.2 * k, 0),
        P(G.tor(0.7 * k, 0.16 * k, PI * 2, 12), 0xc8283a, 0, 3.15 * k, 0, { rx: PI / 2 }), P(G.sph(0.1 * k, 5), 0x1d1d1d, 0.22 * k, 3.9 * k, 0.55 * k), P(G.sph(0.1 * k, 5), 0x1d1d1d, -0.22 * k, 3.9 * k, 0.55 * k)];
      let n = 0;
      for (const [x, z] of [[46, 88], [-118, 96], [-30, 44], [136, 92], [-84, -86], [70, 46], [0, 96], [-140, 10]]) {
        if (n >= 4 || !open(x, z, 2)) continue;
        const k = r.range(0.8, 1.1);
        toy(BL ? X.as([], X.model('snowman', k * 0.78)) : snowman(k), paint, x, Math.max(0, gy(x, z)), z, r.range(-0.5, 0.5) + (BL ? PI / 2 : 0));
        K.circle(x, z, 1.2, gy(x, z) + 4); K.contact(x, z, 1.8, 1.8, 0.35); n++;
      }
    }
  },

  animate(time, dt, game) {
    if (base.animate) base.animate(time, dt, game);
    if (A) for (const l of A.lights) l.twinkle(time);
  },
};
