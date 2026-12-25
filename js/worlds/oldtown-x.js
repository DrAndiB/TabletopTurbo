// World: Old Town Jigsaw on New Year's Eve (Gudde Rutsch!, Silvester Cup 1 of 4). The jigsaw of the Ville Haute
// (oldtown.js) late on 31 December: the lamp is turned down, rockets burst over the far side of the tables, there is
// confetti on the puzzle, party hats and the new year in gold foil. The circuit is the original's, but it is driven
// in drift cars: tap the brake while steering to slide round the Corniche.
import base from './oldtown.js';
import { loadProps } from '../props.js';
import { tmTools, cueOK } from './timemachine-kit.js';
import { xmasTools, bang } from './xmas-kit.js';

const PI = Math.PI, TAU = PI * 2;
let A = null;

export default {
  ...base,
  id: 'oldtown-x',
  name: 'Old Town Jigsaw',
  blurb: 'New Year\'s Eve over the old town: drift cars on the jigsaw, rockets over the Corniche.',
  vehicle: 'drifter',
  spec: { latGrip: 165, maxSpeed: 49, turnRate: 3.4 }, // set up for the tight streets: more grip than on the open drift tables
  aiDrift: 0.2, // the computer drivers mostly keep it tidy here: a slide in these streets ends in the next one
  sound: 'oldtown',
  seed: base.seed + 100,
  headlights: { intensity: 46, distance: 50, angle: 0.62, color: 0xfff0d8 },
  lighting: {
    ...base.lighting,
    sunColor: 0xc0ccff, sunIntensity: 1.25,
    hemiSky: 0x56648e, hemiGround: 0x30262a, hemiIntensity: 0.5,
    envIntensity: 0.3, exposure: 0.92, background: 0x0a0c16,
  },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; if (base.unload) base.unload(); },

  async build(K, settings) {
    await base.build(K, settings);
    const { THREE: T, r } = K;
    const TM = tmTools(K), X = xmasTools(TM);
    const { G, P, toy } = TM;
    const BL = K.simpleProps ? null : await loadProps('winter xmas', K.group); // objects made in Blender
    TM.use(BL);
    A = {};
    // rockets over the far side of the tables
    A.fw = X.fireworks(K, [[-100, 40, -70], [-20, 46, -100], [60, 38, -60], [120, 44, -96], [-60, 36, 10], [30, 42, 50], [110, 36, 20], [-130, 40, 60]], { every: 1.3, spread: 22, size: 0.9 });
    // confetti all over the puzzle
    const bits = [], cols = [0xffd27a, 0xff5a4a, 0x7ad0ff, 0x9dff7a, 0xff9ae0, 0xffffff, 0xe8b93a];
    for (let i = 0; i < 420; i++) {
      const south = r() < 0.32, x = south ? r.range(-134, 134) : r.range(-146, 146), z = south ? r.range(36, 92) : r.range(-92, 20);
      bits.push({ x, y: 0.07, z, ry: r() * TAU, s: r.range(0.6, 1.3), color: r.pick(cols) });
    }
    const foil = K.std({ color: 0xffffff, roughness: 0.4, metalness: 0.3 });
    if (BL) { // round ones and strips
      K.instances(new T.CircleGeometry(0.42, 14).rotateX(-PI / 2), foil, bits.filter((_, i) => i % 2), { colors: true, cast: false });
      K.instances(new T.PlaneGeometry(1.25, 0.42).rotateX(-PI / 2), foil, bits.filter((_, i) => !(i % 2)), { colors: true, cast: false });
    } else K.instances(new T.CircleGeometry(0.55, 6).rotateX(-PI / 2), foil, bits, { colors: true, cast: false });
    // the new year in gold foil, on two sticks, and a few party hats
    const paint = K.plastic(0xffffff, 0.4, { vertexColors: true });
    const spot = X.freeSpot(K, [[-60, -30], [40, -40], [-20, 52], [90, -60], [-100, -60], [60, 50]], 13);
    if (spot) X.yearSign(K, spot[0], spot[1]);
    let n = 0;
    for (const [x, z] of [[-120, -20], [110, 8], [-40, 60], [70, 70], [0, -70], [130, -70], [-120, 60], [20, 10]]) {
      if (n >= 4 || !X.clear(K, x, z, 4)) continue;
      const col = cols[n * 2 % cols.length];
      if (BL) toy(X.as([], X.tinted('hat', col)), null, x, 0, z, n * 1.3);
      else toy([P(G.cone(3, 7.5, 16), col, 0, 3.75, 0), P(G.tor(3, 0.35, TAU, 16), 0xe8b93a, 0, 0.35, 0, { rx: PI / 2 }), P(G.sph(0.8, 8), 0xe8b93a, 0, 7.6, 0)], paint, x, 0, z);
      K.circle(x, z, 3, 7); K.contact(x, z, 4, 4, 0.4); n++;
    }
    if (BL) { // paper streamers between the houses
      const rr = K.rng(31), curls = [];
      for (let i = 0; i < 400 && curls.length < 34; i++) { const x = rr.range ? rr.range(-140, 140) : rr() * 280 - 140, z = rr() * 170 - 88; if (X.clear(K, x, z, 3.5)) curls.push({ x, y: 0.05, z, ry: rr() * TAU, s: 0.55 + rr() * 0.35, color: cols[i % 7] }); }
      for (const k of [0, 1]) BL.many(`streamer${k + 1}`, curls.filter((_, i) => i % 2 === k), { cell: 0, mat: BL.thin });
    }
  },

  tick(dt, time, game) {
    if (base.tick) base.tick(dt, time, game);
    if (!A || !A.fw) return;
    const s = A.fw.due(time);
    if (s && cueOK(game)) bang(game, s, 0.14);
  },

  animate(time, dt, game) {
    if (base.animate) base.animate(time, dt, game);
    if (A && A.fw) A.fw.animate(time);
  },
};
