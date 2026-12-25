// World: Wantermaart Frenzy (Gudde Rutsch!, Wantermaart Cup 1 of 4). The Schueberfouer table (fouer.js) dressed as the
// Christmas market on the Place de la Constitution, where the big wheel stands in winter next to the Gëlle Fra: snow
// on the ground and in the air, market chalets with lit counters, the golden lady on her obelisk, a tall fir in gold
// lights and smaller lit trees. The track, the bumper cars, the rides and the sound are the original's.
import base from './fouer.js';
import { loadProps } from '../props.js';
import { tmTools } from './timemachine-kit.js';
import { xmasTools } from './xmas-kit.js';

let A = null;

export default {
  ...base,
  id: 'wantermaart',
  name: 'Wantermaart Frenzy',
  blurb: 'Bumper cars at the Christmas market: the big wheel, the Gëlle Fra and chalets in the snow.',
  sound: 'fouer',
  snow: true,
  seed: base.seed + 100,

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; if (base.unload) base.unload(); },

  async build(K, settings) {
    await base.build(K, settings);
    const TM = tmTools(K), X = xmasTools(TM);
    const { toy } = TM;
    const BL = K.simpleProps ? null : await loadProps('winter xmas', K.group); // objects made in Blender
    TM.use(BL);
    const b = base.bounds;
    const rink = (x, z) => ((x - 32) / 33.5) ** 2 + ((z - 68) / 22.5) ** 2 < 1; // the bumper-car rink is swept
    if (BL) { await X.snowOn(K, 0.62, 'fouer', ['duck', 'tuft0', 'tuft1', 'flossstick']); X.dusting(K, [b.minX, b.maxX, b.minZ, b.maxZ], { y: 0.07, amount: 0.95, edge: [0.6, 3], road: 0.03, cover: (x, z) => (rink(x, z) ? 0 : 1) }); }
    A = { lights: [] };
    const lit = K.std({ color: 0xffffff, roughness: 0.6, vertexColors: true, emissive: 0xffc070, emissiveIntensity: 0.55 });
    const matte = K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true });
    // the Gëlle Fra, as near the big wheel as there is room
    const gf = X.freeSpot(K, [[74, -22], [70, 8], [84, 26], [60, -30], [44, 6], [20, 20], [0, 30], [-4, -20]], 7);
    if (gf) {
      toy(X.gelleFra(36), K.std({ color: 0xffffff, roughness: 0.5, metalness: 0.25, vertexColors: true, emissive: 0x6a4a10, emissiveIntensity: 0.35 }), gf[0], 0, gf[1], 0.2);
      K.box(gf[0], gf[1], 5.4, 5.4, 0.2, 30); K.contact(gf[0], gf[1], 8, 8, 0.45);
    }
    // the market's great fir in gold lights, and smaller lit trees
    const big = X.freeSpot(K, [[24, 22], [4, 6], [40, -6], [56, 30], [-2, 34], [80, -30], [100, -70]], 9);
    if (big) {
      toy(X.fir(30), matte, big[0], 0, big[1]);
      A.lights.push(X.firLights(K, big[0], big[1], 30, 80, [0xffd27a, 0xffe9a8, 0xffb84a]));
      K.circle(big[0], big[1], 2.6, 30); K.contact(big[0], big[1], 11, 11, 0.4);
    }
    for (const [x, z] of [[-150, -90], [150, -92], [-150, 88], [150, 90], [-100, -70], [60, -78], [-46, 54], [96, 50], [-104, 8], [10, -30]]) {
      if (!X.clear(K, x, z, 6)) continue;
      toy(X.fir(15), matte, x, 0, z);
      A.lights.push(X.firLights(K, x, z, 15, 36));
      K.circle(x, z, 1.4, 15); K.contact(x, z, 5.6, 5.6, 0.3);
    }
    // market chalets wherever a stall fits
    const signs = [0xc8283a, 0x1f8a5b, 0xe8b93a, 0x2f6fe0];
    let k = 0;
    for (const [x, z, a] of [[-60, -84], [-20, -84], [20, -84], [64, -84], [104, -84], [-96, 86], [-40, 88], [70, 90], [120, 88], [-150, -40], [-150, 20], [24, -22], [60, -8], [-4, 18], [90, 20], [-104, -8], [-100, 50]]) {
      if (k >= 9 || !X.clear(K, x, z, 9.5)) continue;
      toy(X.chalet(15, 10, 8, signs[k % 4]), lit, x, 0, z, a ?? 0);
      K.box(x, z, 7.5, 5, 0, 12); K.contact(x, z, 10, 7.5, 0.4);
      k++;
    }
    X.snowfall(K, [b.minX + 4, b.maxX - 4, b.minZ + 4, b.maxZ - 4], { flakes: 520, heaps: 130, margin: 2.6, swept: rink });
    TM.flat(-112, base.bounds.maxZ - 7, 42, 8, (g, w, h) => {
      g.fillStyle = '#14233a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#ffd84a'; g.lineWidth = h * 0.07; g.strokeRect(h * 0.1, h * 0.1, w - h * 0.2, h * 0.8);
      g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.58)}px "Lilita One", sans-serif`; g.fillText('WANTERMAART · LËTZEBUERG', w / 2, h * 0.55, w * 0.92);
    }, { y: 0.06, px: 1024 });
  },

  animate(time, dt, game) {
    if (base.animate) base.animate(time, dt, game);
    if (A) for (const l of A.lights) l.twinkle(time);
  },
};
