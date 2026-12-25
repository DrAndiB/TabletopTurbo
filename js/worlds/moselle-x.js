// World: Crémant Curves in winter dress (Christmas edition, Kleeschen Cup 2 of 4). The same Moselle wine tasting
// (moselle.js) on a cold December afternoon: icing sugar dusted over the vineyard terraces and the village like snow, a
// sugar sieve left on the table, fairy lights on the stone bridge, a mug of Glühwäin, clementines and a plate of
// Boxemännchen, and Kleeschen himself riding the excursion boat up the river, the way he arrives at Remich, while the
// children wait on the bank with a "Wëllkomm Kleeschen" banner. Track, hazards and the boat are the original's.
import base, { boatGroup, riverZ, BRIDGE_X, MOSELLE_TABLE as TB } from './moselle.js';
import { loadProps } from '../props.js';
import { tmTools } from './timemachine-kit.js';
import { xmasTools } from './xmas-kit.js';

const PI = Math.PI;
let A = null;

export default {
  ...base,
  id: 'moselle-x',
  name: 'Crémant Curves',
  blurb: 'Icing-sugar snow on the Moselle vines, and Kleeschen arrives by boat.',
  sound: 'moselle',
  snow: true, // snow falls over this table (a page overlay, see css)
  seed: base.seed + 100,
  lighting: {
    ...base.lighting,
    sunDir: [-0.7, 0.5, -0.36], sunColor: 0xffe2c4, sunIntensity: 2.5,
    hemiSky: 0xcfdcf0, hemiGround: 0x7a6452, hemiIntensity: 0.66,
    exposure: 1.0, background: 0xaab4c4,
    fog: { color: 0xc4ccd8, near: 230, far: 700 },
  },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; if (base.unload) base.unload(); },

  async build(K, settings) {
    await base.build(K, settings);
    const { THREE: T, r, track } = K;
    const TM = tmTools(K), X = xmasTools(TM);
    const { G, P, toy } = TM;
    const BL = K.simpleProps ? null : await loadProps('winter xmas', K.group); // objects made in Blender
    TM.use(BL);
    if (BL) await X.snowOn(K, 0.5, 'moselle', ['pencil', 'card']);
    A = { lights: null, flames: [] };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const glazed = K.phys({ color: 0xffffff, roughness: 0.32, clearcoat: 0.8, clearcoatRoughness: 0.25, vertexColors: true });
    const sugar = K.std({ color: 0xfdfcf8, roughness: 0.95 });

    // ---------------- icing-sugar snow: a fine dusting over the table, heavier drifts off the road ----------------
    {
      const flakes = [], heaps = [];
      for (let i = 0; i < 1400 && flakes.length < 650; i++) {
        const x = r.range(TB.x0 + 4, TB.x1 - 4), z = r.range(TB.z0 + 4, TB.z1 - 4);
        if (!K.offRoad(x, z, 2.2) || Math.abs(z - riverZ(x)) < 12) continue;
        flakes.push({ x, y: 0.06, z, ry: r() * 6, s: r.range(0.5, 1.4) });
      }
      for (let i = 0; i < 500 && heaps.length < 120; i++) {
        const x = r.range(TB.x0 + 6, TB.x1 - 6), z = r.range(TB.z0 + 6, TB.z1 - 6);
        if (!K.offRoad(x, z, 3) || Math.abs(z - riverZ(x)) < 13) continue;
        heaps.push({ x, y: 0.02, z, s: r.range(0.6, 1.7), sy: r.range(0.25, 0.45), ry: r() * 6 });
      }
      if (BL) {
        X.dustPatches(K, flakes);
        for (let k = 0; k < 3; k++) BL.many(`heap${k + 1}`, heaps.filter((_, i) => i % 3 === k).map((o) => ({ ...o, sy: o.sy / o.s })), { cast: false, cell: 0 });
        X.dusting(K, [TB.x0, TB.x1, TB.z0, TB.z1], { y: 0.09, amount: 0.62, cover: (x, z) => Math.min(1, Math.max(0, (Math.abs(z - riverZ(x)) - 11.5) / 2)) });
      } else {
        K.instances(new T.CircleGeometry(0.9, 7).rotateX(-PI / 2), sugar, flakes, { cast: false });
        K.instances(new T.SphereGeometry(1, 14, 6, 0, PI * 2, 0, PI / 2), sugar, heaps, { cast: false });
      }
      // a fine sugar haze lying over the whole table (on the road too, but thin)
      const c = K.TX.makeCanvas(512, 288), g = c.getContext('2d'), rr = K.rng(17);
      for (let i = 0; i < 90; i++) {
        const x = rr() * 512, y = rr() * 288, rad = 12 + rr() * 50, gr = g.createRadialGradient(x, y, 0, x, y, rad);
        gr.addColorStop(0, `rgba(255,255,255,${0.04 + rr() * 0.09})`); gr.addColorStop(1, 'rgba(255,255,255,0)');
        g.fillStyle = gr; g.fillRect(x - rad, y - rad, rad * 2, rad * 2);
      }
      if (!BL) K.mesh(new T.PlaneGeometry(TB.x1 - TB.x0, TB.z1 - TB.z0), K.std({ map: K.TX.toTexture(c, { wrap: false }), transparent: true, roughness: 1, depthWrite: false }), (TB.x0 + TB.x1) / 2, 0.1, (TB.z0 + TB.z1) / 2, { rx: -PI / 2, cast: false });
      // the sieve that did it, with a little heap under it (north-west corner of the table)
      const sx = -150, sz = -82;
      if (BL) BL.place('sieve', sx - 2.5, 0, sz - 3, { ry: 0.1 }); // (clear of the vines)
      else toy([P(G.cyl(7, 7, 2.6, 28), 0xc8ccd4, 0, 1.3, 0), P(G.cyl(6.6, 6.6, 0.2, 28), 0x8a8e96, 0, 0.4, 0), P(G.cyl(0.5, 0.5, 12, 8), 0x2c2c30, 12, 1.6, 0, { rz: PI / 2 })], K.metal(0xffffff, 0.3, { vertexColors: true }), sx, 2.4, sz, 0.4);
      if (!BL) K.mesh(new T.SphereGeometry(6, 16, 8, 0, PI * 2, 0, PI / 2), sugar, sx, 0, sz, { cast: false }).scale.y = 0.5;
      K.circle(sx, sz, 7.5, 6); K.contact(sx, sz, 9, 9, 0.3);
    }

    // ---------------- Kleeschen on the excursion boat's sun deck ----------------
    {
      const grp = boatGroup();
      if (grp) {
        const k = BL ? new T.Group().add(X.kleeschen(3.4).build(BL)) : new T.Mesh(TM.geoOf(X.kleeschen(3.4)), paint);
        k.position.set(-4.6, 3.62, 0.2); k.castShadow = true;
        grp.add(k);
        const h = BL ? new T.Group().add(X.housecker(3.1).build(BL)) : new T.Mesh(TM.geoOf(X.housecker(3.1)), paint);
        h.position.set(-6.4, 3.62, -0.9); h.castShadow = true;
        grp.add(h);
        // a sack of presents on the deck
        const sk = BL ? BL.mesh('sackful') : new T.Mesh(new T.SphereGeometry(1.1, 12, 8), K.std({ color: 0xa8875a, roughness: 1 }));
        if (BL) { sk.position.set(-3.0, 3.62, -1.0); sk.scale.setScalar(0.85); } else { sk.position.set(-3.0, 4.3, -1.1); sk.scale.set(1, 1.15, 1); }
        sk.castShadow = true; grp.add(sk);
      }
    }

    // ---------------- the children waiting on the bank with their banner, by the bridge ----------------
    {
      const bz = (riverZ(BRIDGE_X - 30) + 46) / 2 + 1.5;
      const kids = [[-38, 0xc8283a], [-33, 0x2f6fe0], [-27, 0xf2c23a], [-21, 0x2f8a4a], [-15, 0x7a4ab8]];
      const crowd = [];
      for (const [dx, col] of kids) {
        const x = BRIDGE_X + dx, z = bz + r.range(-0.6, 0.6);
        if (!K.offRoad(x, z, 1)) continue;
        if (BL) { crowd.push({ x, z, color: col, ry: 0.5 * Math.sin(dx) + PI / 2 }); continue; } // (all look down to the river)
        toy([P(G.cyl(0.55, 0.75, 1.8, 8), col, 0, 0.9, 0), P(G.sph(0.55, 8), 0xf1c7a4, 0, 2.2, 0), P(G.sph(0.6, 8), col, 0, 2.55, 0, { sy: 0.6 }), P(G.sph(0.22, 6), 0xffffff, 0, 2.95, 0)], paint, x, 0, z, PI / 2);
      }
      if (BL) for (const k of [0, 1]) BL.many(`child${k + 1}`, crowd.filter((_, i) => i % 2 === k), { cell: 0 });
      // the banner on two sticks
      const c = K.TX.makeCanvas(512, 96), g = c.getContext('2d');
      g.fillStyle = '#fbf6ec'; g.fillRect(0, 0, 512, 96); g.fillStyle = '#c8283a'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '56px "Lilita One", sans-serif'; g.fillText('Wëllkomm Kleeschen!', 256, 52, 490);
      const bx = BRIDGE_X - 27;
      if (BL) BL.place('banner', bx, 0, bz - 1.2, { mat: BL.thin }).rotation.x = -0.45;
      else K.mesh(new T.PlaneGeometry(18, 3.4), K.std({ map: K.TX.toTexture(c, { wrap: false }), roughness: 0.8, side: T.DoubleSide }), bx, 4.6, bz - 1.2, { rx: -0.35 });
      if (!BL) for (const dx of [-9, 9]) toy([P(G.cyl(0.15, 0.15, 6.6, 6), 0x8a5a32, 0, 3.3, 0)], paint, bx + dx, 0, bz - 1.2);
      // little Luxembourg flags in the children's hands
      for (const dx of [-36, -24]) toy(X.flag(4.5), paint, BRIDGE_X + dx + 0.8, 0.6, bz - 0.4);
    }

    // ---------------- fairy lights along both parapets of the stone bridge ----------------
    {
      const zN = 54, zS = 92, lane = riverZ(BRIDGE_X) - 0.8, half = Math.max(lane - zN, zS - lane);
      const topY = (z) => 1.0 + 6.6 * Math.pow(Math.max(0, 1 - ((z - lane) / half) ** 2), 0.7) + 1.3;
      const pts = [];
      for (const sd of [-1, 1]) {
        const line = [];
        for (let k = 0; k <= 14; k++) { const z = zN + ((zS - zN) * k) / 14; line.push([BRIDGE_X + sd * 3.5, topY(z), z]); }
        pts.push(line);
      }
      A.lights = [X.fairyLights(K, pts[0], 2.2), X.fairyLights(K, pts[1], 2.2)];
    }

    // ---------------- the winter table: Glühwäin, clementines, Boxemännchen, a chocolate Kleeschen, candles ----------------
    {
      const place = (x, z, m = 4) => K.offRoad(x, z, m);
      // a mug of mulled wine with an orange slice and a cinnamon stick
      const mx = 122, mz = 88;
      if (place(mx, mz, 9)) {
        if (BL) await X.weed(K, [[mx, mz, 6]], 'moselle', ['viner1', 'viner2', 'vineg1', 'vineg2']);
        if (BL) BL.place('gluhwein', mx, 0, mz, { ry: -2.4 });
        else toy([P(G.cyl(4.6, 4.2, 10, 24), 0xc8283a, 0, 5, 0), P(G.tor(2.6, 0.7, PI, 12), 0xc8283a, 4.9, 5.5, 0, { rz: -PI / 2 }), P(G.cyl(4.1, 4.1, 0.2, 24), 0x5a0f1a, 0, 9.4, 0), P(G.cyl(2.2, 2.2, 0.5, 16), 0xf2a23a, -1.4, 9.7, 1, { rx: 0.2 }), P(G.cyl(0.35, 0.35, 9, 8), 0x8a4a22, 1.4, 11, -0.6, { rz: 0.5 })], K.ceramic(0xffffff, { vertexColors: true }), mx, 0, mz);
        K.circle(mx, mz, 4.8, 11); K.contact(mx, mz, 6, 6, 0.4);
      }
      // a plate of Boxemännchen
      const px = 150, pz = -80;
      if (place(px, pz, 14)) {
        if (BL) BL.place('plate', px, 0.1, pz, { scale: 0.84 });
        else K.mesh(K.lathe([[0, 0.2], [11, 0.2], [12.6, 1.3], [12.9, 1.5], [12.4, 1.6], [10.8, 0.6], [0, 0.5]], 36), K.ceramic(0xf7f4ee), px, 0, pz);
        toy(X.boxemann(12), glazed, px - 1.5, 0.6, pz - 3, 0.5);
        toy(X.boxemann(12), glazed, px + 2, 0.6, pz + 3.5, -0.2);
        K.circle(px, pz, 12.9, 1.8); K.contact(px, pz, 14, 14, 0.35);
      }
      // clementines and a chocolate Kleeschen
      for (const [x, z] of [[-120, -84], [-112, -90], [122, -84], [-160, 10]]) if (place(x, z, 4)) { toy(X.clementine(2.6), glazed, x, 0, z); K.circle(x, z, 2.6, 5); K.contact(x, z, 3.2, 3.2, 0.35); }
      if (place(160, 60, 4)) { toy(X.chocKleeschen(12), K.std({ color: 0xffffff, roughness: 0.22, metalness: 0.85, vertexColors: true }), 160, 0, 60, 0.4); K.circle(160, 60, 2.3, 12); }
      // two candles in brass holders, lit
      for (const [x, z] of [[-60, -86], [96, -86]]) {
        if (!place(x, z, 6)) continue;
        if (BL) BL.place('holder', x, 0, z, { ry: 0.7, scale: 0.95 });
        else toy([P(G.cyl(3.2, 3.6, 1, 20), 0xc9a24a, 0, 0.5, 0)], K.metal(0xffffff, 0.3, { vertexColors: true }), x, 0, z);
        const c = X.candle(K, x, z, 9, 1.2, 0xc8283a);
        c.body.position.y = 1; c.flame.position.y += 1;
        A.flames.push(c.flame);
      }
    }
    void track;
  },

  animate(time, dt, game) {
    base.animate(time, dt, game);
    if (!A) return;
    if (A.lights) for (const l of A.lights) l.twinkle(time);
    for (const f of A.flames) { const k = 1 + 0.12 * Math.sin(time * 13 + f.id) + 0.08 * Math.sin(time * 23); f.scale.set(k, 1.9 * k, k); }
  },
};
