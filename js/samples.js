// Recorded sound, in audio/: engine loops per vehicle type, each world's background and one-shots, and its rendered
// music. All optional: a vehicle or world with no entry here, or a file that fails to load in time, keeps the
// synthesised sound (audio.js, ambience.js, music.js). Sources and licences: audio/CREDITS.md.
//
// Engine loops are stored twice back to back (L L) and play with loopStart a little way in: mp3 decoders differ in
// how much silence they put at the start, and any window of length L inside a doubled loop is seamless.
// Beds are long recordings that loop by crossfading two copies (xf seconds); the file holds loop + xf.
// Music is rendered once with its reverb tail: copy k starts at k * loop and rings over copy k + 1 (no fades),
// and an optional `final` layer runs alongside in sync and fades in on the final lap.
import { XMAS } from './edition.js';

export const ENGINES = {
  // Dec 2026: every loop re-cut away from its old crossfade (it dipped ~2 dB once per loop: a throb at top speed),
  // its slow pitch wander resampled flat where that measurably helped, and its level ridden flat over 0.2 s
  // Mini Cooper S contact recording (on load, steady ~3600 rpm), pitched by the revs the synth computes:
  // rate = (f / f0) ^ bend, so the top gears don't turn into a chipmunk
  sports: { src: 'eng/sports.mp3', loop: 2.609116, f0: 117.96, bend: 0.75, gain: 0.47, lp: [1800, 5000, 4000] },
  // the drift coupé (Drift Cup): a turbo import held at its revs on a dyno; `was`: what the A/B button calls old
  drifter: { src: 'eng/drifter.mp3', loop: 2.433356, f0: 140, bend: 0.75, gain: 0.665, lp: [1900, 5200, 4000],
    was: { src: 'eng/sports.mp3', loop: 2.609116, f0: 128.2, bend: 0.75, gain: 0.47, lp: [1900, 5200, 4000] } },
  // the others: f0 = the revs (audio.js VEH) at which the recording plays at its own pitch, set so half speed
  // sounds ~1.2x up, like the sports car; electric motors span more revs, so they bend less
  formula: { src: 'eng/formula.mp3', loop: 2.351905, f0: 198, bend: 0.75, gain: 0.565, lp: [2200, 6000, 4000] }, // constant fast car engine
  rally: { src: 'eng/rally.mp3', loop: 2.328458, f0: 154, bend: 0.75, gain: 0.215, lp: [1600, 5000, 4000] }, // race car onboard
  // (this file is 8 dB hotter than the others since its re-cut in Dec 2026, hence the low gains)
  // the dune buggy (Pharaoh Cup): the air-cooled flat four of a 1974 VW
  buggy: { src: 'eng/buggy.mp3', loop: 2.371701, f0: 130, bend: 0.75, gain: 0.62, lp: [1300, 4200, 3600],
    was: { src: 'eng/rally.mp3', loop: 2.328458, f0: 138, bend: 0.75, gain: 0.215, lp: [1300, 4200, 3600] } },
  truck: { src: 'eng/truck.mp3', loop: 2.508073, f0: 55, bend: 0.7, gain: 0.527, lp: [900, 2600, 2400] }, // old truck working hard
  monster: { src: 'eng/monster.mp3', loop: 2.441678, f0: 49, bend: 0.7, gain: 0.424, lp: [800, 2400, 2400] }, // V8 hot rod
  suv: { src: 'eng/suv.mp3', loop: 2.688027, f0: 97, bend: 0.7, gain: 0.352, lp: [1200, 3500, 3000] }, // sedan engine
  boat: { src: 'eng/boat.mp3', loop: 2.532766, f0: 104, bend: 0.7, gain: 0.487, lp: [1600, 5000, 4000] }, // outboard at speed
  hover: { src: 'eng/hover.mp3', loop: 2.631066, f0: 62, bend: 0.7, gain: 0.414, lp: [1000, 3000, 3000] }, // air-cushion hovercraft
  // the bobsleigh has no engine: skis racing down a slope (a rush without a pitch, so it bends less)
  bob: { src: 'eng/bob.mp3', loop: 3.031837, f0: 62, bend: 0.6, gain: 0.45, lp: [1400, 3600, 3000],
    was: { src: 'eng/hover.mp3', loop: 2.631066, f0: 62, bend: 0.8, gain: 0.3, lp: [1400, 3600, 3000] } },
  snowmobile: { src: 'eng/snowmobile.mp3', loop: 2.580181, f0: 124, bend: 0.75, gain: 0.487, lp: [1600, 5000, 4000] },
  rover: { src: 'eng/rover.mp3', loop: 2.61517, f0: 688, bend: 0.5, gain: 0.578, lp: [3000, 5000, 3000] }, // electric motor whine
  bumper: { src: 'eng/bumper.mp3', loop: 2.323583, f0: 285, bend: 0.6, gain: 0.533, lp: [1500, 3000, 2000] }, // electric motor hum
  // Topsy-Turvy Cup: a lawn tractor, a mains hum over a small motor, a bath toy's motor, a clockwork
  mower: { src: 'eng/mower.mp3', loop: 3.022494, f0: 92, bend: 0.7, gain: 0.7, lp: [1200, 3800, 3000] },
  magnet: { src: 'eng/magnet.mp3', loop: 2.580227, f0: 210, bend: 0.6, gain: 0.7, lp: [1300, 3200, 2400] },
  duck: { src: 'eng/duck.mp3', loop: 2.615125, f0: 340, bend: 0.5, gain: 0.61, lp: [1800, 4200, 3000] },
  mouse: { src: 'eng/mouse.mp3', loop: 2.992948, f0: 36, bend: 0.5, gain: 0.6, lp: [2200, 5200, 3000] },
};

// the title and lobby theme (no final layer)
export const MENU = XMAS ? { src: 'music/menux.mp3', loop: 71.111111, gain: 2.1 } : { src: 'music/menu.mp3', loop: 58.181814, gain: 2.1 };

// the jingles in one file (_dev/sound/scores/fanfare.py): [start, seconds]; until it is loaded the old bleeps play
export const JINGLES = { src: 'music/fanfare.mp3', gain: 0.27, cuts: { finish: [0.25, 2.3], win: [2.8, 5.6], podium: [8.65, 8.2] } };

// rendered music for a world: main loop and final-lap layer (sound-lab/scores/<id>.py)
const song = (id, loop, o = {}) => ({ src: `music/${id}.mp3`, final: `music/${id}-final.mp3`, loop, gain: 2.1, ...o });

// Recorded hits by what was hit (`mat` on a collider, pushable object or ramp: physics.js), one file for all tables,
// built by _dev/sound/tools/hits.py, which prints the takes. Several takes per material, soft ones and (from strength
// `split`) hard ones; level = gain * (strength / full) ^ curve, matched to the synthesised hits with
// _dev/tools/hit_levels.py. A table uses them when it has `hits: { mat, land, skid }`: what most things on it
// are made of (a `mat` in the world file wins), its landing and its skid. Without land or skid (boats, hovercraft,
// snowmobiles, bumper cars) those stay synthesised, per vehicle type.
export const HITS = {
  src: 'fx/hits.mp3', curve: 0.8, again: 0.07, voices: 6, // again: s before the same material may sound once more
  sets: {
    ceramic: { gain: 0.62, full: 40, split: 26, soft: [[0.2, 0.28], [0.59, 0.25], [0.95, 0.22], [1.28, 0.28]], hard: [[1.67, 0.3], [2.08, 0.3], [2.49, 0.3], [2.9, 0.28]] },
    glass: { gain: 0.82, full: 40, split: 26, soft: [[3.29, 0.24], [3.64, 0.24], [3.99, 0.24], [4.34, 0.22]], hard: [[4.67, 0.21], [4.99, 0.21], [5.31, 0.22], [5.64, 0.21]] },
    metal: { gain: 0.73, full: 40, split: 26, soft: [[5.96, 0.24], [6.31, 0.22], [6.64, 0.24], [6.99, 0.17]], hard: [[7.27, 0.32], [7.7, 0.26], [8.07, 0.28], [8.46, 0.3]] },
    soft: { gain: 0.99, full: 40, split: 20, soft: [[8.87, 0.16], [9.14, 0.14], [9.39, 0.14]], hard: [[9.64, 0.18], [9.93, 0.18], [10.22, 0.18], [10.51, 0.18]] },
    sugar: { gain: 1.32, full: 40, split: 11, soft: [[10.8, 0.1], [11.01, 0.12], [11.24, 0.1], [11.45, 0.12]], hard: [[11.68, 0.12], [11.91, 0.12], [12.14, 0.14], [12.39, 0.14]] },
    car: { gain: 0.79, full: 40, soft: [[12.64, 0.206], [12.956, 0.206], [13.272, 0.206], [13.588, 0.206]] },
    landWood: { gain: 0.63, full: 60, soft: [[13.904, 0.214], [14.228, 0.214], [14.552, 0.214], [14.876, 0.214]] },
    wood: { gain: 1.13, full: 40, split: 26, soft: [[15.2, 0.2], [15.51, 0.2], [15.82, 0.2], [16.13, 0.2]], hard: [[16.44, 0.2], [16.75, 0.19], [17.05, 0.2], [17.36, 0.2]] },
    stone: { gain: 0.645, full: 40, split: 26, soft: [[17.67, 0.18], [17.96, 0.18], [18.25, 0.18], [18.54, 0.15]], hard: [[18.8, 0.2], [19.11, 0.2], [19.42, 0.2], [19.73, 0.2]] },
    plastic: { gain: 0.99, full: 40, split: 26, soft: [[20.04, 0.12], [20.27, 0.18], [20.56, 0.16], [20.83, 0.16]], hard: [[21.1, 0.16], [21.37, 0.17], [21.65, 0.16], [21.92, 0.22]] },
    paper: { gain: 0.6, full: 40, split: 22, soft: [[22.25, 0.18], [22.54, 0.18], [22.83, 0.18], [23.12, 0.18]], hard: [[23.41, 0.2], [23.72, 0.2], [24.03, 0.2], [24.34, 0.2]] },
    rubber: { gain: 0.86, full: 40, split: 26, soft: [[24.65, 0.18], [24.94, 0.18], [25.23, 0.16], [25.5, 0.15]], hard: [[25.76, 0.2], [26.07, 0.2], [26.38, 0.2], [26.69, 0.2]] },
    ball: { gain: 0.92, full: 40, split: 14, soft: [[27, 0.1], [27.21, 0.1], [27.42, 0.11], [27.64, 0.1]], hard: [[27.85, 0.12], [28.08, 0.1], [28.29, 0.1], [28.5, 0.12]] },
    landStone: { gain: 0.54, full: 60, soft: [[28.73, 0.214], [29.054, 0.214], [29.378, 0.214], [29.702, 0.214]] },
    landSoft: { gain: 0.68, full: 60, soft: [[30.026, 0.216], [30.352, 0.216], [30.678, 0.216], [31.004, 0.216]] },
  },
};
// recorded skids: a doubled loop, like the engines
export const SKIDS = {
  wood: { src: 'fx/skid-wood.mp3', loop: 1.66, gain: 0.39 }, // a toy car pushed over a wooden floor, rubber and cloth
  smooth: { src: 'fx/skid-smooth.mp3', loop: 1.66, gain: 0.66 }, // the same with more rubber and less rumble: tile, glass, plastic
  sand: { src: 'fx/skid-sand.mp3', loop: 1.45, gain: 0.39 }, // sand rubbed, small stones rolling
  cloth: { src: 'fx/skid-cloth.mp3', loop: 1.45, gain: 0.39 }, // carpet and felt
};

// Recorded one-shots that belong to single tables, one small file (_dev/sound/tools/shots.py). A table that has `shots: true` plays them
// instead of the synthesised cue of the same name (ambience.js CUES); `hits: { car: 'squeak' }` adds one to its car-to-car bumps.
export const SHOTS = {
  src: 'fx/topsy.mp3',
  sets: {
    creak: { gain: 1.05, takes: [[0.2, 1.86]] }, // the fridge door comes open, bottles rattling
    slam: { gain: 0.72, takes: [[2.26, 1.0], [3.46, 0.8]] },
    trap: { gain: 0.5, takes: [[4.46, 0.512], [5.172, 0.512]] }, // a mousetrap
    meow: { gain: 0.46, takes: [[5.884, 1.05], [7.134, 1.0], [8.334, 0.95]] }, // the last one hisses
    squeak: { gain: 0.42, takes: [[9.484, 0.24], [9.924, 0.2], [10.324, 0.18], [10.704, 0.22], [11.124, 0.26], [11.584, 0.22], [12.004, 0.28]] }, // bath ducks
  },
};

// Driving through a liquid, by the name a table gives its surface (`liquid: 'jam'`): a table needs nothing else, and a name that
// is not here stays silent. One small file per liquid (_dev/sound/tools/liquids.py). Takes are [start, length] in it:
//   in, out  crossing the edge; { gain, full: the speed at which it is loudest, takes }
//   roll     thick liquids: one smack per `step` of way, at least `every` s apart
//   loop     thin ones: a steady spray that follows the speed, [start, length] stored twice
//   synth    [frequency, seconds, level] of the noise burst that stands in while the file is missing
export const LIQUIDS = {
  voices: 5, again: 0.09, loops: 2, rival: 0.35, // at most: takes at once, spraying cars at once; a rival's level next to a player's
  sets: {
    jam: {
      src: 'fx/liquid-jam.mp3', synth: [900, 0.22, 0.8],
      in: { gain: 0.186, full: 28, takes: [[0.100, 0.315], [0.505, 0.333], [0.928, 0.357]] },
      roll: { gain: 0.225, full: 24, step: 2, every: 0.09, takes: [[1.375, 0.108], [1.573, 0.110], [1.773, 0.120], [1.983, 0.141], [2.214, 0.120], [2.424, 0.142], [2.656, 0.112], [2.858, 0.125]] },
      out: { gain: 0.22, full: 11, takes: [[3.073, 0.270], [3.433, 0.245], [3.768, 0.250]] },
    },
    honey: {
      src: 'fx/liquid-honey.mp3', synth: [520, 0.35, 0.8],
      in: { gain: 0.25, full: 45, takes: [[0.100, 0.570], [0.760, 0.524], [1.374, 0.580]] },
      roll: { gain: 0.24, full: 30, step: 4.5, every: 0.24, takes: [[2.044, 0.400], [2.534, 0.333], [2.958, 0.400], [3.448, 0.422], [3.960, 0.375]] },
      out: { gain: 0.236, full: 11, takes: [[4.425, 0.533], [5.048, 0.509], [5.647, 0.412]] },
    },
    milk: {
      src: 'fx/liquid-milk.mp3', synth: [2600, 0.18, 0.5],
      in: { gain: 0.24, full: 47, takes: [[0.100, 0.420], [0.610, 0.380], [1.080, 0.360]] },
      loop: { gain: 0.8, full: 47, at: [2.820, 1.05] },
      out: { gain: 0.3, full: 30, takes: [[1.530, 0.380], [2.000, 0.330], [2.420, 0.310]] },
    },
    water: {
      src: 'fx/liquid-water.mp3', synth: [5000, 0.16, 0.4],
      in: { gain: 0.37, full: 47, takes: [[0.100, 0.382], [0.572, 0.365], [1.027, 0.400]] },
      loop: { gain: 0.3, full: 47, at: [2.701, 1.15] },
      out: { gain: 0.21, full: 47, takes: [[1.517, 0.545], [2.152, 0.458]] },
    },
    // heavy, squelching
    mud: {
      src: 'fx/liquid-mud.mp3', synth: [700, 0.25, 0.8],
      in: { gain: 0.253, full: 45, takes: [[0.100, 0.255], [0.445, 0.277], [0.812, 0.294]] },
      roll: { gain: 0.24, full: 26, step: 2.1, every: 0.1, takes: [[1.196, 0.115], [1.401, 0.125], [1.616, 0.130], [1.836, 0.120], [2.046, 0.120], [2.256, 0.100], [2.446, 0.120], [2.656, 0.115]] },
      out: { gain: 0.235, full: 12, takes: [[2.861, 0.285], [3.236, 0.270], [3.596, 0.299]] },
    },
    cocoa: {
      src: 'fx/liquid-cocoa.mp3', synth: [850, 0.24, 0.8],
      in: { gain: 0.183, full: 45, takes: [[0.100, 0.453], [0.643, 0.427], [1.160, 0.400]] },
      roll: { gain: 0.264, full: 26, step: 2.2, every: 0.1, takes: [[1.650, 0.104], [1.844, 0.114], [2.048, 0.116], [2.255, 0.108], [2.453, 0.107], [2.650, 0.091], [2.831, 0.109], [3.031, 0.105]] },
      out: { gain: 0.242, full: 12, takes: [[3.226, 0.272], [3.588, 0.261], [3.939, 0.285]] },
    },
    slime: {
      src: 'fx/liquid-slime.mp3', synth: [1000, 0.26, 0.8],
      in: { gain: 0.176, full: 44, takes: [[0.100, 0.310], [0.500, 0.326], [0.916, 0.277]] },
      roll: { gain: 0.161, full: 26, step: 2.6, every: 0.13, takes: [[1.282, 0.144], [1.517, 0.156], [1.762, 0.113], [1.965, 0.165], [2.220, 0.122], [2.432, 0.156], [2.678, 0.118]] },
      out: { gain: 0.281, full: 12, takes: [[2.885, 0.284], [3.259, 0.285], [3.634, 0.211]] },
    },
    tar: {
      src: 'fx/liquid-tar.mp3', synth: [450, 0.35, 0.8],
      in: { gain: 0.275, full: 42, takes: [[0.100, 0.399], [0.589, 0.440], [1.120, 0.461]] },
      roll: { gain: 0.332, full: 26, step: 3.6, every: 0.19, takes: [[1.671, 0.176], [1.937, 0.186], [2.213, 0.210], [2.513, 0.187], [2.791, 0.194], [3.074, 0.161], [3.325, 0.181], [3.597, 0.170]] },
      out: { gain: 0.285, full: 12, takes: [[3.857, 0.432], [4.378, 0.432], [4.901, 0.432]] },
    },
    wasabi: {
      src: 'fx/liquid-wasabi.mp3', synth: [900, 0.2, 0.8],
      in: { gain: 0.233, full: 48, takes: [[0.100, 0.229], [0.419, 0.258], [0.766, 0.227]] },
      roll: { gain: 0.242, full: 28, step: 2.2, every: 0.11, takes: [[1.083, 0.125], [1.298, 0.131], [1.519, 0.143], [1.752, 0.162], [2.004, 0.139], [2.234, 0.164], [2.488, 0.129], [2.707, 0.149]] },
      out: { gain: 0.228, full: 13, takes: [[2.945, 0.287], [3.323, 0.260], [3.673, 0.261]] },
    },
    paint: {
      src: 'fx/liquid-paint.mp3', synth: [1000, 0.24, 0.8],
      in: { gain: 0.139, full: 46, takes: [[0.100, 0.390], [0.580, 0.368], [1.038, 0.385]] },
      roll: { gain: 0.149, full: 26, step: 2, every: 0.09, takes: [[1.513, 0.115], [1.718, 0.118], [1.925, 0.120], [2.135, 0.100], [2.325, 0.105], [2.520, 0.120]] },
      out: { gain: 0.194, full: 12, takes: [[2.730, 0.322], [3.143, 0.294], [3.527, 0.332]] },
    },
    // tacky, pulling at the tyres
    syrup: {
      src: 'fx/liquid-syrup.mp3', synth: [600, 0.32, 0.8],
      in: { gain: 0.295, full: 42, takes: [[0.100, 0.483], [0.673, 0.444], [1.208, 0.493]] },
      roll: { gain: 0.266, full: 28, step: 3.8, every: 0.2, takes: [[1.791, 0.328], [2.209, 0.273], [2.572, 0.328], [2.990, 0.346], [3.426, 0.307]] },
      out: { gain: 0.275, full: 13, takes: [[3.823, 0.509], [4.423, 0.486], [4.998, 0.381]] },
    },
    glue: {
      src: 'fx/liquid-glue.mp3', synth: [650, 0.3, 0.8],
      in: { gain: 0.212, full: 45, takes: [[0.100, 0.373], [0.563, 0.350], [1.003, 0.343]] },
      roll: { gain: 0.212, full: 28, step: 2.8, every: 0.15, takes: [[1.436, 0.172], [1.699, 0.180], [1.969, 0.180], [2.239, 0.185], [2.514, 0.175]] },
      out: { gain: 0.241, full: 14, takes: [[2.779, 0.321], [3.189, 0.305], [3.584, 0.312]] },
    },
    cola: {
      src: 'fx/liquid-cola.mp3', synth: [2200, 0.22, 0.6],
      in: { gain: 0.186, full: 47, takes: [[0.100, 0.570], [0.760, 0.539], [1.389, 0.599]] },
      roll: { gain: 0.31, full: 28, step: 2.3, every: 0.11, takes: [[2.078, 0.120], [2.288, 0.100], [2.478, 0.125], [2.693, 0.105], [2.888, 0.125]] },
      out: { gain: 0.333, full: 20, takes: [[3.103, 0.429], [3.621, 0.450], [4.161, 0.409]] },
    },
    // greasy: a soft smear
    oil: {
      src: 'fx/liquid-oil.mp3', synth: [900, 0.25, 0.6],
      in: { gain: 0.141, full: 45, takes: [[0.100, 0.471], [0.661, 0.444], [1.195, 0.471]] },
      loop: { gain: 0.329, full: 40, at: [3.114, 1.2000] },
      out: { gain: 0.118, full: 26, takes: [[1.756, 0.378], [2.223, 0.378], [2.691, 0.333]] },
    },
    butter: {
      src: 'fx/liquid-butter.mp3', synth: [700, 0.28, 0.6],
      in: { gain: 0.229, full: 47, takes: [[0.100, 0.574], [0.764, 0.542], [1.396, 0.574]] },
      loop: { gain: 0.312, full: 45, at: [3.658, 1.2000] },
      out: { gain: 0.191, full: 38, takes: [[2.060, 0.461], [2.610, 0.461], [3.161, 0.406]] },
    },
    wax: {
      src: 'fx/liquid-wax.mp3', synth: [1200, 0.2, 0.6],
      in: { gain: 0.287, full: 44, takes: [[0.100, 0.376], [0.566, 0.356], [1.012, 0.376]] },
      loop: { gain: 0.409, full: 42, at: [2.620, 1.2000] },
      out: { gain: 0.207, full: 34, takes: [[1.478, 0.302], [1.871, 0.302], [2.263, 0.267]] },
    },
    // thin: a light splash and spray
    wine: {
      src: 'fx/liquid-wine.mp3', synth: [2800, 0.18, 0.5],
      in: { gain: 0.426, full: 43, takes: [[0.100, 0.350], [0.540, 0.340], [0.970, 0.345]] },
      loop: { gain: 0.463, full: 42, at: [2.638, 1.0500] },
      out: { gain: 0.32, full: 26, takes: [[1.405, 0.320], [1.815, 0.310], [2.215, 0.333]] },
    },
    soy: {
      src: 'fx/liquid-soy.mp3', synth: [2400, 0.2, 0.5],
      in: { gain: 0.352, full: 50, takes: [[0.100, 0.380], [0.570, 0.370], [1.029, 0.375]] },
      loop: { gain: 0.336, full: 45, at: [2.747, 1.0500] },
      out: { gain: 0.276, full: 28, takes: [[1.494, 0.327], [1.911, 0.317], [2.318, 0.339]] },
    },
    ink: {
      src: 'fx/liquid-ink.mp3', synth: [2000, 0.2, 0.5],
      in: { gain: 0.36, full: 50, takes: [[0.100, 0.415], [0.605, 0.405], [1.099, 0.410]] },
      loop: { gain: 0.263, full: 45, at: [2.876, 1.0500] },
      out: { gain: 0.279, full: 38, takes: [[1.599, 0.335], [2.024, 0.325], [2.440, 0.347]] },
    },
    cocktail: {
      src: 'fx/liquid-cocktail.mp3', synth: [3200, 0.18, 0.5],
      in: { gain: 0.384, full: 45, takes: [[0.100, 0.439], [0.629, 0.439], [1.158, 0.439]] },
      loop: { gain: 0.404, full: 42, at: [2.895, 1.0500] },
      out: { gain: 0.324, full: 28, takes: [[1.687, 0.311], [2.089, 0.301], [2.480, 0.325]] },
    },
    coolant: {
      src: 'fx/liquid-coolant.mp3', synth: [2200, 0.2, 0.5],
      in: { gain: 0.32, full: 42, takes: [[0.100, 0.396], [0.586, 0.386], [1.063, 0.391]] },
      loop: { gain: 0.393, full: 40, at: [2.903, 1.0500] },
      out: { gain: 0.147, full: 26, takes: [[1.544, 0.378], [2.012, 0.378], [2.480, 0.333]] },
    },
    coffee: {
      src: 'fx/liquid-coffee.mp3', synth: [2400, 0.2, 0.5],
      in: { gain: 0.257, full: 47, takes: [[0.100, 0.368], [0.558, 0.358], [1.006, 0.363]] },
      roll: { gain: 0.159, full: 42, step: 2.6, every: 0.13, takes: [[1.459, 0.112], [1.661, 0.125], [1.876, 0.112], [2.079, 0.109], [2.278, 0.120]] },
      loop: { gain: 0.215, full: 42, at: [3.733, 1.0500] },
      out: { gain: 0.265, full: 20, takes: [[2.488, 0.324], [2.902, 0.314], [3.306, 0.337]] },
    },
    // thicker, or with something going on in it
    fakeblood: {
      src: 'fx/liquid-fakeblood.mp3', synth: [1800, 0.22, 0.55],
      in: { gain: 0.185, full: 46, takes: [[0.100, 0.400], [0.590, 0.400], [1.080, 0.375]] },
      loop: { gain: 0.254, full: 42, at: [2.819, 1.0500] },
      out: { gain: 0.186, full: 28, takes: [[1.545, 0.334], [1.969, 0.324], [2.383, 0.346]] },
    },
    acid: {
      src: 'fx/liquid-acid.mp3', synth: [4000, 0.3, 0.45],
      in: { gain: 0.15, full: 46, takes: [[0.100, 0.838], [1.028, 0.890], [2.008, 0.793]] },
      loop: { gain: 0.215, full: 42, at: [5.107, 1.0500] },
      out: { gain: 0.177, full: 26, takes: [[2.891, 0.647], [3.628, 0.687], [4.406, 0.611]] },
    },
    vinegar: {
      src: 'fx/liquid-vinegar.mp3', synth: [4500, 0.3, 0.45],
      in: { gain: 0.214, full: 44, takes: [[0.100, 0.672], [0.862, 0.645], [1.597, 0.702]] },
      loop: { gain: 0.244, full: 42, at: [4.137, 1.0500] },
      out: { gain: 0.132, full: 28, takes: [[2.389, 0.500], [2.979, 0.478], [3.547, 0.500]] },
    },
    potion: {
      src: 'fx/liquid-potion.mp3', synth: [2000, 0.22, 0.5],
      in: { gain: 0.385, full: 45, takes: [[0.100, 0.350], [0.540, 0.340], [0.970, 0.345]] },
      roll: { gain: 0.211, full: 42, step: 3, every: 0.1, takes: [[1.405, 0.112], [1.607, 0.110], [1.807, 0.045], [1.942, 0.135], [2.167, 0.067]] },
      loop: { gain: 0.287, full: 42, at: [3.289, 1.0500] },
      out: { gain: 0.337, full: 30, takes: [[2.323, 0.232], [2.645, 0.245], [2.980, 0.218]] },
    },
    // foam, pushed aside by hovercraft
    suds: {
      src: 'fx/liquid-suds.mp3', synth: [3500, 0.3, 0.4],
      in: { gain: 0.255, full: 40, takes: [[0.100, 0.571], [0.761, 0.571], [1.423, 0.571]] },
      loop: { gain: 0.406, full: 38, at: [3.967, 1.3500] },
      out: { gain: 0.324, full: 27, takes: [[2.084, 0.545], [2.720, 0.545], [3.355, 0.522]] },
    },
    lather: {
      src: 'fx/liquid-lather.mp3', synth: [2800, 0.32, 0.4],
      in: { gain: 0.237, full: 45, takes: [[0.100, 0.571], [0.761, 0.571], [1.423, 0.571]] },
      loop: { gain: 0.353, full: 38, at: [4.370, 1.3500] },
      out: { gain: 0.383, full: 27, takes: [[2.084, 0.682], [2.856, 0.682], [3.628, 0.652]] },
    },
    // a pond, deeper than the puddles
    lake: {
      src: 'fx/liquid-lake.mp3', synth: [2500, 0.3, 0.6],
      in: { gain: 0.233, full: 43, takes: [[0.100, 0.494], [0.684, 0.525], [1.299, 0.533]] },
      roll: { gain: 0.266, full: 38, step: 3.6, every: 0.17, takes: [[1.922, 0.225], [2.237, 0.250], [2.577, 0.275], [2.942, 0.188], [3.221, 0.225]] },
      loop: { gain: 0.304, full: 38, at: [5.216, 1.1500] },
      out: { gain: 0.223, full: 26, takes: [[3.536, 0.750], [4.376, 0.750]] },
    },
  },
};
export const WORLDS = {
  breakfast: {
    hits: { land: 'landWood', skid: 'wood' },
    music: { src: 'music/breakfast.mp3', final: 'music/breakfast-final.mp3', loop: 61.935488, gain: 2.1 },
    // a quiet kitchen with birds outside, and a window open onto the garden
    beds: [
      { src: 'amb/breakfast-room.mp3', loop: 40, xf: 2, g: 0.24 },
      { src: 'amb/breakfast-window.mp3', loop: 31, xf: 2, g: 0.24, pan: 0.35 },
    ],
    fx: {
      src: 'amb/breakfast-fx.mp3',
      cuts: {
        clink: [[0.28, 0.94], [1.48, 0.94], [2.68, 0.94], [3.88, 0.94], [5.08, 0.94], [6.28, 0.94], [7.48, 0.94], [8.68, 0.94]],
        cups: [[9.88, 1.34], [11.48, 1.14], [12.88, 1.54]],
        stir: [[14.68, 2.64], [17.58, 2.64]],
        kettle: [[20.48, 11.34]],
      },
    },
    // [cut, min gap, max gap, first after, level]: like ambience.js, one cut picked at random each time
    ev: [['clink', 5, 13, 3, 0.19], ['cups', 9, 20, 6, 0.19], ['stir', 14, 30, 8, 0.15], ['kettle', 45, 80, 20, 0.15]],
  },
  garden: {
    hits: { mat: 'wood', land: 'landSoft', skid: 'sand' },
    music: song('garden', 57.931043),
    // a summer garden: birds, a breeze in the leaves; bees and a mower far off
    beds: [
      { src: 'amb/garden-bed1.mp3', loop: 44, xf: 2, g: 0.204 },
    ],
    fx: {
      src: 'amb/garden-fx.mp3',
      cuts: {
        bee: [[0.28, 4.54], [5.08, 4.54], [9.88, 5.04]],
        mower: [[15.18, 16.04]],
      },
    },
    ev: [['bee', 8, 18, 4, 0.136], ['mower', 40, 70, 15, 0.111]],
  },
  gingerbread: {
    hits: { mat: 'sugar' },
    music: song('gingerbread', 62.608685),
    // a cosy room with a crackling fire
    beds: [
      { src: 'amb/gingerbread-bed1.mp3', loop: 40, xf: 2, g: 0.589, pan: -0.2 },
    ],
    fx: {
      src: 'amb/gingerbread-fx.mp3',
      cuts: {
        pop: [[0.28, 0.54], [1.08, 0.54], [1.88, 0.54], [2.68, 0.54], [3.48, 0.54], [4.28, 0.54], [5.08, 0.54], [5.88, 0.54]],
      },
    },
    ev: [['pop', 3, 9, 2, 0.367]],
  },
  toybox: {
    hits: { mat: 'wood', land: 'landWood', skid: 'cloth' },
    music: song('toybox', 58.181814),
    // a quiet child's room; wind-up toys and squeaks
    beds: [
      { src: 'amb/toybox-bed1.mp3', loop: 30, xf: 2, g: 0.209 },
    ],
    fx: {
      src: 'amb/toybox-fx.mp3',
      cuts: {
        windup: [[0.28, 4.54], [5.08, 3.04]],
        squeak: [[8.38, 0.64], [9.28, 0.64], [10.18, 0.64], [11.08, 0.64]],
      },
    },
    ev: [['windup', 9, 20, 3, 0.131], ['squeak', 12, 28, 7, 0.104]],
  },
  desk: {
    hits: { mat: 'plastic', land: 'landWood', skid: 'wood' },
    music: song('desk', 60.0),
    // a study: a clock ticking, pencil scratches
    beds: [
      { src: 'amb/desk-bed1.mp3', loop: 40, xf: 2, g: 0.221, pan: 0.2 },
    ],
    fx: {
      src: 'amb/desk-fx.mp3',
      cuts: {
        scratch: [[0.28, 2.54], [3.08, 2.54], [5.88, 2.54]],
      },
    },
    ev: [['scratch', 5, 12, 2, 0.147]],
  },
  bathroom: {
    hits: { mat: 'plastic' },
    music: song('bathroom', 60.952381),
    // a bathroom: drips, the drain gurgles, bubbles
    beds: [
      { src: 'amb/bathroom-bed1.mp3', loop: 22, xf: 2, g: 0.216 },
    ],
    fx: {
      src: 'amb/bathroom-fx.mp3',
      cuts: {
        gurgle: [[0.28, 5.04]],
        bubbles: [[5.58, 1.24], [7.08, 1.24], [8.58, 1.24]],
      },
    },
    ev: [['gurgle', 12, 25, 6, 0.135], ['bubbles', 6, 14, 3, 0.135]],
  },
  pool: {
    hits: { mat: 'wood', land: 'landSoft', skid: 'cloth' },
    music: song('pool', 65.084739),
    // a pub with a pool table
    beds: [
      { src: 'amb/pool-bed1.mp3', loop: 50, xf: 2, g: 0.337 },
    ],
    fx: {
      src: 'amb/pool-fx.mp3',
      cuts: {
        clacks: [[0.28, 1.44], [1.98, 1.44], [3.68, 1.44]],
      },
    },
    ev: [['clacks', 6, 14, 2, 0.26]],
  },
  watertable: {
    hits: { mat: 'soft' },
    music: song('watertable', 60.0),
    // water lapping; gulls
    beds: [
      { src: 'amb/watertable-bed1.mp3', loop: 50, xf: 2, g: 0.417 },
    ],
    fx: {
      src: 'amb/watertable-fx.mp3',
      cuts: {
        gulls: [[0.28, 4.04], [4.58, 4.04], [8.88, 4.04]],
      },
    },
    ev: [['gulls', 10, 24, 5, 0.226]],
  },
  workshop: {
    hits: { mat: 'metal', land: 'landWood', skid: 'sand' },
    music: song('workshop', 61.714286),
    // a wooden workshop; a radio being tuned, a drill
    beds: [
      { src: 'amb/workshop-bed1.mp3', loop: 50, xf: 2, g: 0.254 },
    ],
    fx: {
      src: 'amb/workshop-fx.mp3',
      cuts: {
        radio: [[0.28, 4.04], [4.58, 4.04]],
        drill: [[8.88, 3.04], [12.18, 3.04]],
      },
    },
    ev: [['radio', 10, 22, 4, 0.138], ['drill', 18, 35, 9, 0.138]],
  },
  boardroom: {
    hits: { mat: 'paper', land: 'landWood', skid: 'wood' },
    music: song('boardroom', 60.952381),
    // an office: air conditioning, people at work; keyboards
    beds: [
      { src: 'amb/boardroom-bed1.mp3', loop: 50, xf: 2, g: 0.244 },
    ],
    fx: {
      src: 'amb/boardroom-fx.mp3',
      cuts: {
        typing: [[0.28, 3.04], [3.58, 3.04], [6.88, 3.04]],
      },
    },
    ev: [['typing', 5, 12, 1.5, 0.167]],
  },
  mars: {
    hits: { mat: 'stone', land: 'landSoft', skid: 'sand' },
    music: song('mars', 60.0),
    // thin wind over a desert; radio blips
    beds: [
      { src: 'amb/mars-bed1.mp3', loop: 38, xf: 2, g: 0.417 },
    ],
    fx: {
      src: 'amb/mars-fx.mp3',
      cuts: {
        beeps: [[0.28, 2.64], [3.18, 3.04], [6.48, 3.04]],
      },
    },
    ev: [['beeps', 9, 20, 3, 0.192]],
  },
  railway: {
    hits: { mat: 'wood', land: 'landWood', skid: 'wood' },
    music: song('railway', 57.6),
    // open country, birds; a train passing far off
    beds: [
      { src: 'amb/railway-bed1.mp3', loop: 50, xf: 2, g: 0.327 },
    ],
    fx: {
      src: 'amb/railway-fx.mp3',
      cuts: {
        train: [[0.28, 18.04]],
      },
    },
    ev: [['train', 45, 80, 20, 0.163]],
  },
  pinball: {
    hits: { mat: 'metal', land: 'landWood', skid: 'smooth' },
    music: song('pinball', 61.538458),
    // an amusement arcade; pinball bells and flippers
    beds: [
      { src: 'amb/pinball-bed1.mp3', loop: 50, xf: 2, g: 0.217 },
    ],
    fx: {
      src: 'amb/pinball-fx.mp3',
      cuts: {
        ding: [[0.28, 1.24], [1.78, 1.24], [3.28, 1.24], [4.78, 1.24], [6.28, 1.24]],
        flip: [[7.78, 0.64], [8.68, 0.64], [9.58, 0.64], [10.48, 0.64]],
      },
    },
    ev: [['ding', 4, 10, 1, 0.151], ['flip', 3, 8, 2, 0.14]],
  },
  chemlab: {
    hits: { mat: 'glass', land: 'landStone', skid: 'smooth' },
    music: song('chemlab', 64.615374),
    // a lab: equipment hum, bubbling flasks
    beds: [
      { src: 'amb/chemlab-bed1.mp3', loop: 50, xf: 2, g: 0.192 },
      { src: 'amb/chemlab-bed2.mp3', loop: 18, xf: 2, g: 0.139, pan: 0.3 },
    ],
    fx: {
      src: 'amb/chemlab-fx.mp3',
      cuts: {
        boil: [[0.28, 5.04]],
      },
    },
    ev: [['boil', 12, 24, 6, 0.113]],
  },
  dollhouse: {
    hits: { mat: 'wood', land: 'landWood', skid: 'wood' },
    music: song('dollhouse', 62.608685),
    // wind howling round an old house; creaks; distant thunder
    beds: [
      { src: 'amb/dollhouse-bed1.mp3', loop: 50, xf: 2, g: 0.191 },
    ],
    fx: {
      src: 'amb/dollhouse-fx.mp3',
      cuts: {
        creak: [[0.28, 1.64], [2.18, 1.64], [4.08, 1.64], [5.98, 1.64], [7.88, 1.64], [9.78, 1.64]],
        thunder: [[11.68, 14.04]],
      },
    },
    ev: [['creak', 6, 14, 3, 0.118], ['thunder', 24, 45, 12, 0.142]],
  },
  // bars locked to the balance wheel (one swing = 2.8 s = one bar), see SampledPlayer sync
  watchmaker: {
    hits: { mat: 'metal', land: 'landStone', skid: 'smooth' },
    music: song('watchmaker', 61.6, { sync: 2.8 }),
    // a quiet workshop with clocks; winding
    beds: [
      { src: 'amb/watchmaker-bed1.mp3', loop: 50, xf: 2, g: 0.238 },
    ],
    fx: {
      src: 'amb/watchmaker-fx.mp3',
      cuts: {
        wind: [[0.28, 5.04], [5.58, 3.54]],
      },
    },
    ev: [['wind', 14, 28, 6, 0.14]],
  },
  moselle: {
    hits: { mat: 'wood', land: 'landWood', skid: 'wood' },
    music: song('moselle', 60.0),
    // the Moselle valley from the Moselhöhenweg; glasses clink
    beds: [
      { src: 'amb/moselle-bed1.mp3', loop: 50, xf: 2, g: 0.282 },
    ],
    fx: {
      src: 'amb/moselle-fx.mp3',
      cuts: {
        glasses: [[0.28, 1.24], [1.78, 1.24], [3.28, 1.24], [4.78, 1.24], [6.28, 1.24], [7.78, 2.04]],
      },
    },
    ev: [['glasses', 8, 18, 3, 0.175]],
  },
  fouer: {
    hits: { mat: 'rubber' },
    music: song('fouer', 60.0),
    // a funfair: the dodgem rink and the crowd; cheers
    beds: [
      { src: 'amb/fouer-bed1.mp3', loop: 50, xf: 2, g: 0.337 },
      { src: 'amb/fouer-bed2.mp3', loop: 40, xf: 2, g: 0.245, pan: 0.3 },
    ],
    fx: {
      src: 'amb/fouer-fx.mp3',
      cuts: {
        cheer: [[0.28, 5.04], [5.58, 5.04]],
      },
    },
    ev: [['cheer', 16, 32, 8, 0.199]],
  },
  grund: {
    hits: { mat: 'stone', land: 'landWood', skid: 'wood' },
    music: song('grund', 58.181814),
    // a stream by the old quarter; church bells now and then
    beds: [
      { src: 'amb/grund-bed1.mp3', loop: 29.6, xf: 2, g: 0.405 },
    ],
    fx: {
      src: 'amb/grund-fx.mp3',
      cuts: {
        bells: [[0.28, 20.04]],
      },
    },
    ev: [['bells', 45, 75, 15, 0.239]],
  },
  oldtown: {
    hits: { mat: 'paper', land: 'landWood', skid: 'wood' },
    music: song('oldtown', 55.652177),
    // a town square; pigeons
    beds: [
      { src: 'amb/oldtown-bed1.mp3', loop: 50, xf: 2, g: 0.297 },
    ],
    fx: {
      src: 'amb/oldtown-fx.mp3',
      cuts: {
        coo: [[0.28, 3.54], [4.08, 3.54], [7.88, 3.54]],
      },
    },
    ev: [['coo', 6, 14, 2, 0.189]],
  },
  // The sixteen tables of 2026. An orchestral overture-waltz:
  stage: {
    hits: { mat: 'wood', land: 'landWood', skid: 'wood' },
    music: song('stage', 55.384615),
    // a full house, hushed; the boards creak, applause
    beds: [
      { src: 'amb/stage-bed1.mp3', loop: 46, xf: 2, g: 0.2 },
    ],
    fx: {
      src: 'amb/stage-fx.mp3',
      cuts: {
        creak: [[0.28, 1.64], [2.18, 1.64], [4.08, 1.64], [5.98, 1.64]],
        applause: [[7.88, 5.04], [13.18, 5.04]],
      },
    },
    ev: [['creak', 9, 20, 4, 0.11], ['applause', 28, 55, 14, 0.12]],
  },
  bowling: {
    hits: { mat: 'wood', land: 'landWood', skid: 'smooth' },
    music: song('bowling', 63.157891),
    // a bowling alley; strikes on other lanes, a cheer
    beds: [
      { src: 'amb/bowling-bed1.mp3', loop: 46, xf: 2, g: 0.363 },
    ],
    fx: {
      src: 'amb/bowling-fx.mp3',
      cuts: {
        pins: [[0.28, 2.64], [3.18, 2.64], [6.08, 1.24], [7.58, 1.24]],
        cheer: [[9.08, 3.64]],
      },
    },
    ev: [['pins', 6, 14, 2, 0.16], ['cheer', 24, 45, 12, 0.123]],
  },
  butter: {
    hits: { mat: 'metal', land: 'landWood', skid: 'wood' },
    music: song('butter', 60),
    // a kitchen with the fridge humming; cutlery and glasses, the oven timer
    beds: [
      { src: 'amb/butter-bed1.mp3', loop: 40, xf: 2, g: 0.313 },
    ],
    fx: {
      src: 'amb/butter-fx.mp3',
      cuts: {
        clink: [[0.28, 0.94], [1.48, 0.94], [2.68, 0.94], [3.88, 0.94], [5.08, 0.94], [6.28, 0.94], [7.48, 0.94]],
        timer: [[8.68, 3.54]],
      },
    },
    ev: [['clink', 5, 13, 3, 0.171], ['timer', 40, 70, 18, 0.114]],
  },
  longgrass: {
    hits: { mat: 'soft', land: 'landSoft', skid: 'cloth' },
    music: song('longgrass', 53.333333),
    // a pitch in the garden: children playing far off, wind in the trees; bees, a whistle, a cheer
    beds: [
      { src: 'amb/longgrass-bed1.mp3', loop: 44, xf: 2, g: 0.24 },
    ],
    fx: {
      src: 'amb/longgrass-fx.mp3',
      cuts: {
        bee: [[0.28, 4.54], [5.08, 4.54], [9.88, 5.04]],
        whistle: [[15.18, 1.44]],
        cheer: [[16.88, 3.64], [20.78, 3.64]],
      },
    },
    ev: [['bee', 8, 18, 4, 0.136], ['whistle', 22, 45, 9, 0.07], ['cheer', 26, 55, 14, 0.09]],
  },
  fridge: {
    hits: { mat: 'metal', land: 'landStone', skid: 'smooth' },
    shots: true,
    music: song('fridge', 68.571429),
    // a quiet kitchen with the fridge humming; bottles, the egg timer, a drip
    beds: [
      { src: 'amb/fridge-bed1.mp3', loop: 34, xf: 2, g: 0.3 },
    ],
    fx: {
      src: 'amb/fridge-fx.mp3',
      cuts: {
        clink: [[0.28, 0.94], [1.48, 0.94], [2.68, 0.94], [3.88, 0.94], [5.08, 0.94], [6.28, 0.94]],
        drip: [[7.48, 0.54], [8.28, 0.54], [9.08, 0.54], [9.88, 0.54], [10.68, 0.54]],
        timer: [[11.48, 3.54]],
      },
    },
    ev: [['clink', 6, 15, 3, 0.16], ['drip', 5, 14, 6, 0.1], ['timer', 45, 80, 22, 0.1]],
  },
  duck: {
    hits: { mat: 'ceramic', land: 'landStone', skid: 'smooth', car: 'squeak' },
    shots: true,
    music: song('duck', 60),
    // a kitchen in use, water lapping in the sink; toy ducks, bubbles, the kettle
    beds: [
      { src: 'amb/duck-bed1.mp3', loop: 40, xf: 2, g: 0.26 },
      { src: 'amb/duck-bed2.mp3', loop: 30, xf: 2, g: 0.3, near: [[-30, 0], [12, 0], [55, 0]], r: 60 },
    ],
    fx: {
      src: 'amb/duck-fx.mp3',
      cuts: {
        quack: [[0.28, 0.6], [1.14, 0.62], [2.02, 0.64], [2.92, 0.62]],
        bubbles: [[3.8, 2.44]],
        clink: [[6.5, 0.94], [7.7, 0.94], [8.9, 0.94], [10.1, 0.94], [11.3, 0.94]],
        kettle: [[12.5, 11.34]],
      },
    },
    ev: [['quack', 9, 20, 5, 0.1], ['bubbles', 7, 16, 3, 0.12], ['clink', 9, 20, 6, 0.14], ['kettle', 50, 85, 24, 0.1]],
  },
  cheese: {
    hits: { mat: 'soft', land: 'landSoft', skid: 'cloth' },
    shots: true,
    music: song('cheese', 57.313424),
    // a dinner party around the board; glasses, a cork, and mice
    beds: [
      { src: 'amb/cheese-bed1.mp3', loop: 34, xf: 2, g: 0.22 },
    ],
    fx: {
      src: 'amb/cheese-fx.mp3',
      cuts: {
        glasses: [[0.28, 1.14], [1.68, 1.14], [3.08, 1.14], [4.48, 1.14]],
        cork: [[5.88, 0.54]],
        mice: [[6.68, 1.44], [8.38, 1.24], [9.88, 1.24], [11.38, 1.34]],
      },
    },
    ev: [['glasses', 7, 16, 3, 0.14], ['cork', 28, 60, 16, 0.12], ['mice', 10, 24, 7, 0.07]],
  },
  castle: {
    hits: { mat: 'wood', land: 'landWood', skid: 'wood' },
    music: song('castle', 60.952381),
    // a castle courtyard in the morning; horses, the smith
    beds: [
      { src: 'amb/castle-bed1.mp3', loop: 46, xf: 2, g: 0.191 },
    ],
    fx: {
      src: 'amb/castle-fx.mp3',
      cuts: {
        horse: [[0.28, 3.04], [3.58, 3.04]],
        anvil: [[6.88, 2.64], [9.78, 2.64], [12.68, 2.64]],
      },
    },
    ev: [['horse', 16, 34, 6, 0.098], ['anvil', 14, 30, 10, 0.0802]],
  },
  dino: {
    hits: { mat: 'plastic', land: 'landSoft', skid: 'sand' },
    music: song('dino', 57.931043),
    // a jungle full of birds and insects; the volcano grumbling
    beds: [
      { src: 'amb/dino-bed1.mp3', loop: 46, xf: 2, g: 0.24 },
    ],
    fx: {
      src: 'amb/dino-fx.mp3',
      cuts: {
        rumble: [[0.28, 6.04], [6.58, 6.04]],
      },
    },
    ev: [['rumble', 24, 46, 12, 0.13]],
  },
  giza: {
    hits: { mat: 'soft', land: 'landSoft', skid: 'sand' },
    music: song('giza', 56),
    // a sunny garden: birds, a breeze; a bee
    beds: [
      { src: 'amb/giza-bed1.mp3', loop: 46, xf: 2, g: 0.174 },
    ],
    fx: {
      src: 'amb/giza-fx.mp3',
      cuts: {
        bee: [[0.28, 4.54], [5.08, 4.54], [9.88, 5.04]],
      },
    },
    ev: [['bee', 9, 20, 4, 0.111]],
  },
  nile: {
    hits: { mat: 'stone' },
    music: song('nile', 55.384626),
    // the river lapping at the bank; splashes, frogs
    beds: [
      { src: 'amb/nile-bed1.mp3', loop: 48, xf: 2, g: 0.496 },
    ],
    fx: {
      src: 'amb/nile-fx.mp3',
      cuts: {
        splash: [[0.28, 1.44]],
        frog: [[1.98, 3.24]],
      },
    },
    ev: [['splash', 8, 18, 3, 0.187], ['frog', 14, 30, 8, 0.129]],
  },
  pass: {
    hits: { mat: 'stone', land: 'landWood', skid: 'smooth' },
    music: song('pass', 64),
    // high up: wind, a stream, birds; cow bells far off
    beds: [
      { src: 'amb/pass-bed1.mp3', loop: 44, xf: 2, g: 0.352 },
      { src: 'amb/pass-bed2.mp3', loop: 36, xf: 2, g: 0.211, pan: 0.3 },
    ],
    fx: {
      src: 'amb/pass-fx.mp3',
      cuts: {
        bells: [[0.28, 5.04], [5.58, 5.04], [10.88, 5.04]],
      },
    },
    ev: [['bells', 12, 26, 4, 0.172]],
  },
  pirate: {
    hits: { mat: 'wood' },
    music: song('pirate', 62.608685),
    // waves and gulls; timbers creaking
    beds: [
      { src: 'amb/pirate-bed1.mp3', loop: 48, xf: 2, g: 0.513 },
    ],
    fx: {
      src: 'amb/pirate-fx.mp3',
      cuts: {
        creak: [[0.28, 2.24], [2.78, 2.24], [5.28, 2.24], [7.78, 2.24]],
        gulls: [[10.28, 3.54], [14.08, 3.54]],
      },
    },
    ev: [['creak', 8, 18, 3, 0.175], ['gulls', 10, 24, 6, 0.161]],
  },
  robot: {
    hits: { mat: 'metal', land: 'landWood', skid: 'smooth' },
    music: song('robot', 61.714286),
    // a machine hall humming; computers beeping
    beds: [
      { src: 'amb/robot-bed1.mp3', loop: 46, xf: 2, g: 0.359 },
    ],
    fx: {
      src: 'amb/robot-fx.mp3',
      cuts: {
        beeps: [[0.28, 3.04], [3.58, 3.04], [6.88, 1.597]],
      },
    },
    ev: [['beeps', 9, 20, 3, 0.122]],
  },
  rooftop: {
    hits: { mat: 'stone', land: 'landStone', skid: 'smooth' },
    music: song('rooftop', 64.615374),
    // a city at night after the rain; a siren far off, car horns
    beds: [
      { src: 'amb/rooftop-bed1.mp3', loop: 46, xf: 2, g: 0.417 },
      { src: 'amb/rooftop-bed2.mp3', loop: 14, xf: 1.5, g: 0.3, near: [[121, 10], [154, -30], [125, -96], [24, -40], [158, 50]], r: 45 }, // fans of the air conditioners
      { src: 'amb/rooftop-bed3.mp3', loop: 9, xf: 1, g: 0.3, near: [[34, -96]], r: 60 }, // the flickering cat sign
    ],
    fx: {
      src: 'amb/rooftop-fx.mp3',
      cuts: {
        siren: [[0.28, 12.04]],
        horn: [[12.58, 1.64], [14.48, 1.64], [16.38, 1.64]],
      },
    },
    ev: [['horn', 12, 28, 6, 0.132], ['siren', 45, 80, 20, 0.132]],
  },
  sushi: {
    hits: { mat: 'ceramic', land: 'landWood', skid: 'wood' },
    music: song('sushi', 61.714286),
    // a busy restaurant; dishes, the bell at the pass
    beds: [
      { src: 'amb/sushi-bed1.mp3', loop: 48, xf: 2, g: 0.314 },
    ],
    fx: {
      src: 'amb/sushi-fx.mp3',
      cuts: {
        clink: [[0.28, 0.94], [1.48, 0.94], [2.68, 0.94], [3.88, 0.94], [5.08, 0.94], [6.28, 0.94], [7.48, 0.94]],
        bell: [[8.68, 2.54]],
      },
    },
    ev: [['clink', 4, 10, 2, 0.167], ['bell', 14, 28, 6, 0.12]],
  },
  tomb: {
    hits: { mat: 'stone', land: 'landStone', skid: 'sand' },
    music: song('tomb', 58.181814),
    // deep inside the stone: a hollow draught, drips
    beds: [
      { src: 'amb/tomb-bed1.mp3', loop: 46, xf: 2, g: 0.24 },
    ],
    fx: {
      src: 'amb/tomb-fx.mp3',
      cuts: {
        drip: [[0.28, 0.94], [1.48, 0.94], [2.68, 0.94], [3.88, 0.94], [5.08, 0.94], [6.28, 0.94], [7.48, 0.94]],
      },
    },
    ev: [['drip', 4, 10, 2, 0.13]],
  },
  valley: {
    hits: { mat: 'stone', land: 'landSoft', skid: 'sand' },
    music: song('valley', 64),
    // desert wind; sand blown over the road
    beds: [
      { src: 'amb/valley-bed1.mp3', loop: 46, xf: 2, g: 0.447 },
    ],
    fx: {
      src: 'amb/valley-fx.mp3',
      cuts: {
        sand: [[0.28, 5.04]],
      },
    },
    ev: [['sand', 9, 22, 4, 0.191]],
  },
  vinyl: {
    hits: { mat: 'plastic' },
    music: song('vinyl', 61.935488, { sync: 4 * 60 / 124 }),
    // a club filling up; a record crackling, a cheer
    beds: [
      { src: 'amb/vinyl-bed1.mp3', loop: 46, xf: 2, g: 0.381 },
      { src: 'amb/vinyl-bed2.mp3', loop: 34, xf: 2, g: 0.191, pan: -0.3 },
    ],
    fx: {
      src: 'amb/vinyl-fx.mp3',
      cuts: {
        cheer: [[0.28, 3.64]],
      },
    },
    ev: [['cheer', 16, 32, 7, 0.166]],
  },
  volcano: {
    hits: { mat: 'paper', land: 'landWood', skid: 'smooth' },
    music: song('volcano', 59.259252),
    // a school hall during the science fair; fizz, the volcano grumbling
    beds: [
      { src: 'amb/volcano-bed1.mp3', loop: 46, xf: 2, g: 0.351 },
      { src: 'amb/volcano-bed2.mp3', loop: 36, xf: 2, g: 0.234, pan: 0.2 },
    ],
    fx: {
      src: 'amb/volcano-fx.mp3',
      cuts: {
        rumble: [[0.28, 6.04], [6.58, 6.04]],
      },
    },
    ev: [['rumble', 18, 36, 8, 0.224]],
  },
  // Gudde Rutsch: the twelve Christmas tables (the four winter ones borrow the sound of the table they are laid on)
  slippers: {
    hits: { mat: 'wood', land: 'landWood', skid: 'wood' },
    music: song('slippers', 60.952381),
    // the hall on Kleeschen morning: a robin outside the door, the house waking up, church bells far off
    beds: [
      { src: 'amb/slippers-bed1.mp3', loop: 46, xf: 2, g: 0.221, pan: 0.2 },
    ],
    fx: {
      src: 'amb/slippers-fx.mp3',
      cuts: {
        creak: [[0.28, 1.64], [2.18, 1.64], [4.08, 1.64], [5.98, 1.64]],
        jingle: [[7.88, 2.44], [10.58, 2.44]],
        bells: [[13.28, 16.04]],
      },
    },
    ev: [['creak', 9, 20, 4, 0.129], ['jingle', 14, 30, 7, 0.111], ['bells', 45, 80, 20, 0.111]],
  },
  bakery: {
    hits: { mat: 'wood', land: 'landWood', skid: 'wood' },
    music: song('bakery', 57.6),
    // a bakery before dawn: people at work, trays, the oven timer
    beds: [
      { src: 'amb/bakery-bed1.mp3', loop: 37.2, xf: 2, g: 0.316 },
    ],
    fx: {
      src: 'amb/bakery-fx.mp3',
      cuts: {
        tray: [[0.28, 1.64], [2.18, 1.64], [4.08, 1.64]],
        clink: [[5.98, 0.94], [7.18, 0.94], [8.38, 0.94], [9.58, 0.94], [10.78, 0.94], [11.98, 0.94], [13.18, 0.94]],
        timer: [[14.38, 3.54]],
      },
    },
    ev: [['tray', 8, 18, 3, 0.185], ['clink', 5, 13, 2, 0.185], ['timer', 35, 65, 16, 0.145]],
  },
  himmelsland: {
    hits: { mat: 'wood', land: 'landWood', skid: 'wood' },
    music: song('himmelsland', 60),
    // the letter office in the evening: a hushed hall, stamps, a typewriter
    beds: [
      { src: 'amb/himmelsland-bed1.mp3', loop: 46, xf: 2, g: 0.207 },
    ],
    fx: {
      src: 'amb/himmelsland-fx.mp3',
      cuts: {
        stamp: [[0.28, 0.74], [1.28, 0.74], [2.28, 0.74], [3.28, 0.74], [4.28, 0.74], [5.28, 0.74]],
        typing: [[6.28, 3.24], [9.78, 3.24], [13.28, 3.24]],
      },
    },
    ev: [['stamp', 5, 13, 2, 0.121], ['typing', 9, 20, 5, 0.103]],
  },
  kinnekswiss: {
    hits: { mat: 'wood' },
    music: song('kinnekswiss', 57.931043),
    // an ice rink outdoors: skates and voices, a cheer
    beds: [
      { src: 'amb/kinnekswiss-bed1.mp3', loop: 46, xf: 2, g: 0.219 },
      { src: 'amb/kinnekswiss-bed2.mp3', loop: 40, xf: 2, g: 0.109, pan: 0.3 },
    ],
    fx: {
      src: 'amb/kinnekswiss-fx.mp3',
      cuts: {
        skate: [[0.28, 2.24], [2.78, 2.24]],
        cheer: [[5.28, 5.04], [10.58, 5.04]],
      },
    },
    ev: [['skate', 6, 14, 2, 0.119], ['cheer', 18, 36, 8, 0.109]],
  },
  viichten: {
    hits: { mat: 'paper' },
    music: song('viichten', 58.181814),
    // a snowy road at night: wind, a raven, church bells far off
    beds: [
      { src: 'amb/viichten-bed1.mp3', loop: 46, xf: 2, g: 0.432 },
    ],
    fx: {
      src: 'amb/viichten-fx.mp3',
      cuts: {
        raven: [[0.28, 2.64], [3.18, 2.64]],
        bells: [[6.08, 18.04]],
      },
    },
    ev: [['raven', 14, 30, 6, 0.216], ['bells', 40, 70, 15, 0.234]],
  },
  barbara: {
    hits: { mat: 'stone', land: 'landStone', skid: 'sand' },
    music: song('barbara', 62.222222),
    // down in the mine: water running, picks in another gallery, a tub on the rails
    beds: [
      { src: 'amb/barbara-bed1.mp3', loop: 24, xf: 1.5, g: 0.309 },
      { src: 'amb/barbara-bed2.mp3', loop: 44, xf: 2, g: 0.155, pan: 0.3 },
    ],
    fx: {
      src: 'amb/barbara-fx.mp3',
      cuts: {
        pick: [[0.28, 1.04], [1.58, 1.04], [2.88, 1.04], [4.18, 1.04], [5.48, 1.04], [6.78, 1.04]],
        tub: [[8.08, 4.04], [12.38, 4.04]],
      },
    },
    ev: [['pick', 5, 12, 2, 0.167], ['tub', 16, 34, 8, 0.167]],
  },
  beemchen: {
    hits: { mat: 'wood', land: 'landWood', skid: 'cloth' },
    music: song('beemchen', 64),
    // the parlour: a fire in the hearth, glasses, a clockwork train
    beds: [
      { src: 'amb/beemchen-bed1.mp3', loop: 46, xf: 2, g: 0.309, pan: -0.2 },
    ],
    fx: {
      src: 'amb/beemchen-fx.mp3',
      cuts: {
        clink: [[0.28, 1.24], [1.78, 1.24], [3.28, 1.24], [4.78, 1.24], [6.28, 1.24]],
        train: [[7.78, 4.54], [12.58, 4.54]],
      },
    },
    ev: [['clink', 8, 18, 4, 0.167], ['train', 14, 30, 8, 0.155]],
  },
  traipen: {
    hits: { mat: 'ceramic', land: 'landSoft', skid: 'cloth' },
    music: song('traipen', 57.6),
    // a stand at the Christmas market: sausages in the pan, glasses, the bells at midnight
    beds: [
      { src: 'amb/traipen-bed1.mp3', loop: 46, xf: 2, g: 0.17 },
    ],
    fx: {
      src: 'amb/traipen-fx.mp3',
      cuts: {
        clink: [[0.28, 0.94], [1.48, 0.94], [2.68, 0.94], [3.88, 0.94], [5.08, 0.94], [6.28, 0.94], [7.48, 0.94]],
        bells: [[8.68, 18.04]],
      },
    },
    ev: [['clink', 7, 16, 4, 0.092], ['bells', 26, 50, 8, 0.092]],
  },
  findel: {
    hits: { mat: 'metal', land: 'landSoft', skid: 'smooth' },
    music: song('findel', 60),
    // the apron at night: engines idling, a jet passing, a loader backing up
    beds: [
      { src: 'amb/findel-bed1.mp3', loop: 33, xf: 2, g: 0.38 },
    ],
    fx: {
      src: 'amb/findel-fx.mp3',
      cuts: {
        jet: [[0.28, 9.04]],
        reverse: [[9.58, 4.04]],
      },
    },
    ev: [['jet', 28, 55, 10, 0.222], ['reverse', 18, 38, 5, 0.158]],
  },
  routbreck: {
    hits: { mat: 'stone', land: 'landStone', skid: 'smooth' },
    music: song('routbreck', 64),
    // on the bridge: wind and the town far below, a tram and its bell
    beds: [
      { src: 'amb/routbreck-bed1.mp3', loop: 46, xf: 2, g: 0.339 },
    ],
    fx: {
      src: 'amb/routbreck-fx.mp3',
      cuts: {
        tram: [[0.28, 7.04]],
        bell: [[7.58, 1.09]],
      },
    },
    ev: [['tram', 20, 42, 7, 0.198], ['bell', 13, 30, 4, 0.141]],
  },
  mellerdall: {
    hits: { mat: 'stone' },
    music: song('mellerdall', 60.952381),
    // the frozen valley: a stream under the ice, the ice cracking, an owl
    beds: [
      { src: 'amb/mellerdall-bed1.mp3', loop: 46, xf: 2, g: 0.408 },
    ],
    fx: {
      src: 'amb/mellerdall-fx.mp3',
      cuts: {
        ice: [[0.28, 2.24], [2.78, 2.24], [5.28, 2.24]],
        owl: [[7.78, 2.64]],
      },
    },
    ev: [['ice', 9, 20, 4, 0.221], ['owl', 22, 45, 10, 0.204]],
  },
  midnight: {
    hits: { mat: 'ceramic' },
    music: song('midnight', 58.181814),
    // New Year's Eve: a party, corks and glasses, fireworks over the town
    beds: [
      { src: 'amb/midnight-bed1.mp3', loop: 46, xf: 2, g: 0.207 },
    ],
    fx: {
      src: 'amb/midnight-fx.mp3',
      cuts: {
        cork: [[0.28, 1.44], [1.98, 0.707]],
        glasses: [[2.947, 2.04], [5.247, 1.24], [6.747, 1.24], [8.247, 1.24]],
        fireworks: [[9.747, 3.04], [13.047, 3.04], [16.347, 3.54]],
      },
    },
    ev: [['cork', 12, 28, 5, 0.112], ['glasses', 7, 16, 3, 0.112], ['fireworks', 10, 24, 7, 0.121]],
  },
};

// Sound pilot: the tables whose new music or new effects can be compared with what they had before. With ?ab=1 a
// button in the race flips between the two (main.js, Sound.setOld); without it the new sound simply plays.
export const PILOT = {
  music: new Set(['stage', 'bowling', 'butter', 'castle', 'dino', 'giza', 'nile', 'pass', 'pirate', 'robot', 'rooftop', 'sushi', 'tomb', 'valley', 'vinyl', 'volcano',
    'slippers', 'bakery', 'himmelsland', 'kinnekswiss', 'viichten', 'barbara', 'beemchen', 'traipen', 'findel', 'routbreck', 'mellerdall', 'midnight']),
  fx: new Set(Object.keys(WORLDS).filter((w) => WORLDS[w].hits)),
};

const BASE = new URL('../audio/', import.meta.url).href;

// files fetched before there is an AudioContext (the menu theme, while the title screen waits for a click)
const early = new Map();
export function prefetch(src) {
  if (early.has(src)) return;
  const p = fetch(BASE + src).then((r) => { if (!r.ok) throw new Error(r.status + ' ' + src); return r.arrayBuffer(); });
  p.catch(() => {}); // load() reports it
  early.set(src, p);
}

export class SampleLib {
  constructor(ctx) { this.ctx = ctx; this.bufs = new Map(); this.pending = new Map(); this.old = false; this.ab = false; }
  get(src) { return this.bufs.get(src) || null; }
  load(src) {
    if (this.bufs.has(src)) return Promise.resolve(this.bufs.get(src));
    let p = this.pending.get(src);
    if (!p) {
      const bytes = early.get(src) || fetch(BASE + src).then((r) => { if (!r.ok) throw new Error(r.status + ' ' + src); return r.arrayBuffer(); });
      early.delete(src);
      p = bytes.then((a) => new Promise((ok, no) => this.ctx.decodeAudioData(a, ok, no)))
        .then((b) => { this.bufs.set(src, b); return b; })
        .catch((e) => { console.warn('sound file skipped:', e.message || e); this.bufs.set(src, null); return null; })
        .finally(() => this.pending.delete(src));
      this.pending.set(src, p);
    }
    return p;
  }
  // everything a race on this world needs; resolves when loaded or after `wait` seconds, whichever comes first
  // (files still loading then are used from the next race on)
  preload(world, vtype, wait = 4) {
    const W = WORLDS[world], E = ENGINES[vtype], list = [JINGLES.src];
    if (E) list.push(E.src, this.ab && E.was && E.was.src);
    if (W) {
      if (W.music) list.push(W.music.src, W.music.final);
      for (const b of W.beds || []) list.push(b.src);
      if (W.fx) list.push(W.fx.src);
      if (W.hits) list.push(HITS.src, SKIDS[W.hits.skid] && SKIDS[W.hits.skid].src);
      if (W.shots) list.push(SHOTS.src);
    }
    // decoded music is big (50 to 60 MB a table): keep this table's, the menu theme and the engine loops, drop the rest
    const keep = new Set(list.filter(Boolean)); keep.add(MENU.src);
    for (const k in ENGINES) keep.add(ENGINES[k].src);
    for (const src of [...this.bufs.keys()]) if (!keep.has(src)) this.bufs.delete(src);
    const all = Promise.all(list.filter(Boolean).map((s) => this.load(s)));
    return Promise.race([all, new Promise((r) => setTimeout(r, wait * 1000))]);
  }
  engine(vtype) {
    const N = ENGINES[vtype], E = this.old && N && N.was ? N.was : N;
    return E && this.get(E.src) ? E : null;
  }
  menu() { return this.get(MENU.src) ? MENU : null; }
  music(world) {
    if (this.old && PILOT.music.has(world)) return null; // A/B: back to the synthesised piece
    const M = WORLDS[world] && WORLDS[world].music; return M && this.get(M.src) ? M : null;
  }
  // the table's recorded hits, or null: none, still loading, or the A/B button is on the previous sound
  hits(world) {
    const W = WORLDS[world];
    return W && W.hits && !(this.old && PILOT.fx.has(world)) && this.get(HITS.src) ? W.hits : null;
  }
  // a one-shot recorded for this table, or null
  shot(world, name) { const W = WORLDS[world]; return W && W.shots && Object.hasOwn(SHOTS.sets, name) && this.get(SHOTS.src) ? SHOTS.sets[name] : null; }
  // Where a take really starts: mp3 decoders put up to ~50 ms of silence at the front of a file, too late for a crash.
  // The first sample near `at` that reaches 4 % of the take's peak, found once per take.
  onset(src, at) {
    const M = this.onsets || (this.onsets = new Map()), k = src + at;
    let t = M.get(k);
    if (t == null) {
      const b = this.get(src), sr = b.sampleRate, d = b.getChannelData(0), a = Math.max(0, Math.round((at - 0.06) * sr)), z = Math.min(d.length, a + Math.round(0.14 * sr));
      let pk = 0, i = a;
      for (let j = a; j < z; j++) pk = Math.max(pk, Math.abs(d[j]));
      while (i < z && Math.abs(d[i]) < pk * 0.04) i++;
      t = Math.max(0, i / sr - 0.0005); M.set(k, t);
    }
    return t;
  }
  ambience(world) { const W = WORLDS[world]; return W && W.beds && W.beds.every((b) => b.near || this.get(b.src)) ? W : null; }
}

// ---------------------------------------------------------------- music: same interface as music.js Player
export class SampledPlayer {
  constructor(lib, M, dest) {
    const ctx = (this.ctx = lib.ctx);
    this.M = M; this.main = lib.get(M.src); this.fin = M.final ? lib.get(M.final) : null;
    this.out = ctx.createGain(); this.out.gain.value = 0; this.out.connect(dest);
    this.finG = ctx.createGain(); this.finG.gain.value = 0; this.finG.connect(this.out);
    this.live = []; this.running = false; this.final = false;
  }
  // sync: {g0, off()} as for music.js Player: the loop's start falls on game time g0 (+ whole loops), off() = audio
  // minus game time. A synced player starts mid-loop where the game clock says and re-locks if the clocks drift.
  start(t, sync = null) {
    this.sync = sync; this.running = true;
    const off = this.syncPos(t);
    if (off) { this.play(t, off); this.k = 1; } else this.k = 0;
    this.t0 = t - off;
    const g = this.out.gain, t0 = Math.max(this.ctx.currentTime, t - 0.05);
    g.cancelScheduledValues(0); g.setValueAtTime(0, t0); g.linearRampToValueAtTime(this.M.gain, t0 + 0.1);
  }
  // where in the loop audio time t falls by the game clock (0 when not synced)
  syncPos(t) {
    if (!this.sync) return 0;
    const L = this.M.loop;
    return (((t - this.sync.off() - this.sync.g0) % L) + L) % L;
  }
  // copies are queued once they are less than `until` away; a copy started mid-way (resume) gets an offset
  play(t, off = 0) {
    const ctx = this.ctx;
    for (const [b, to] of [[this.main, this.out], [this.fin, this.finG]]) {
      if (!b) continue;
      const s = ctx.createBufferSource(); s.buffer = b; s.connect(to); s.start(Math.max(t, ctx.currentTime), off);
      s.onended = () => { s.disconnect(); this.live = this.live.filter((x) => x.s !== s); };
      this.live.push({ s, t: t - off });
    }
  }
  pump(until) {
    if (!this.running) return;
    if (this.sync) {
      // drift from the game clock (long frames, a slow tab): past 0.12 s, pick the loop up again where it should be
      const now = this.ctx.currentTime, L = this.M.loop, want = this.syncPos(now), have = (((now - this.t0) % L) + L) % L;
      let err = want - have; if (err > L / 2) err -= L; if (err < -L / 2) err += L;
      if (Math.abs(err) > 0.12 && now > (this.relock || 0)) { this.relock = now + 2; this.pause(); this.resume(); return; }
    }
    while (this.t0 + this.k * this.M.loop < until) { this.play(this.t0 + this.k * this.M.loop); this.k++; }
  }
  setFinal(on) {
    this.final = on;
    const t = this.ctx.currentTime; this.finG.gain.cancelScheduledValues(t); this.finG.gain.setTargetAtTime(on ? 1 : 0, t, 0.6);
  }
  hush(fade) {
    const t = this.ctx.currentTime;
    this.out.gain.cancelScheduledValues(t); this.out.gain.setTargetAtTime(0, t, fade / 4);
    for (const x of this.live) try { x.s.stop(t + fade + 0.05); } catch (e) { /* stopped */ }
    this.live = [];
  }
  pause() {
    if (!this.running) return;
    this.running = false;
    // where the loop is now, so resume carries on from there
    this.pos = ((this.ctx.currentTime - this.t0) % this.M.loop + this.M.loop) % this.M.loop;
    this.hush(0.12);
  }
  resume() {
    if (this.running || this.stopped) return;
    const t = this.ctx.currentTime + 0.05, pos = this.sync ? this.syncPos(t) : this.pos || 0;
    this.running = true;
    this.play(t, pos);
    this.t0 = t - pos; this.k = 1;
    this.out.gain.cancelScheduledValues(t); this.out.gain.setTargetAtTime(this.M.gain, t, 0.08);
    if (this.final) this.setFinal(true);
  }
  stop(fade = 0.5) {
    if (this.stopped) return;
    this.stopped = true; this.running = false;
    this.hush(fade);
    setTimeout(() => { try { this.out.disconnect(); } catch (e) { /* gone */ } }, (fade + 1) * 1000);
  }
}

// ---------------------------------------------------------------- background: same interface as ambience.js Ambience
export class SampledAmbience {
  constructor(lib, W, dest, rnd) {
    const ctx = (this.ctx = lib.ctx);
    this.W = W; this.lib = lib; this.r = rnd;
    this.out = ctx.createGain(); this.out.gain.value = 0; this.out.connect(dest);
    this.beds = W.beds.filter((b) => lib.get(b.src)).map((b) => {
      const g = ctx.createGain(); g.gain.value = b.near ? 0 : b.g;
      let node = g;
      if (b.pan && ctx.createStereoPanner) { const p = ctx.createStereoPanner(); p.pan.value = b.pan; g.connect(p); node = p; }
      node.connect(this.out);
      return { b, buf: lib.get(b.src), g, next: 0, live: [] };
    });
    this.fx = W.fx ? lib.get(W.fx.src) : null;
    this.running = false; this.next = [];
  }
  start(t) {
    // each bed starts somewhere random in its loop, so two worlds' visits never sound the same
    for (const B of this.beds) { const off = this.r() * B.b.loop; this.bedCopy(B, t, off, 0.05); B.next = t + B.b.loop - off; }
    this.next = (this.W.ev || []).map((e) => t + (e[3] ?? 1) + this.r() * 2);
    this.out.gain.setValueAtTime(0, t); this.out.gain.linearRampToValueAtTime(1, t + 1.5);
    this.running = true;
  }
  // beds with a place on the table (near: [[x, z], ...], heard within r) rise as the camera comes by (Sound.frame, every frame)
  follow(x, z) {
    for (const { b, g } of this.beds) {
      if (!b.near) continue;
      const k = Math.max(0, 1 - Math.min(...b.near.map((p) => Math.hypot(p[0] - x, p[1] - z))) / b.r);
      g.gain.setTargetAtTime(b.g * k * k * (3 - 2 * k), this.ctx.currentTime, 0.2);
    }
  }
  // one copy of a bed from `off`, fading in over `fin` and out over the crossfade at its end
  bedCopy(B, t, off, fin) {
    const ctx = this.ctx, s = ctx.createBufferSource(), g = ctx.createGain(), xf = B.b.xf, end = t + B.b.loop + xf - off;
    s.buffer = B.buf; s.connect(g); g.connect(B.g);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(1, t + fin);
    g.gain.setValueAtTime(1, end - xf); g.gain.linearRampToValueAtTime(0, end);
    s.start(t, off); s.stop(end + 0.05);
    const x = { s, g }; B.live.push(x);
    s.onended = () => { s.disconnect(); g.disconnect(); B.live = B.live.filter((y) => y !== x); };
  }
  pump(until) {
    if (!this.running) return;
    const now = this.ctx.currentTime;
    for (const B of this.beds) while (B.next < until) { this.bedCopy(B, B.next, 0, B.b.xf); B.next += B.b.loop; }
    (this.W.ev || []).forEach((e, i) => {
      let n = 0;
      while (this.next[i] < until && n++ < 8) {
        if (this.next[i] > now - 0.05) this.oneShot(e[0], this.next[i], e[4] ?? 1, (this.r() * 2 - 1) * 0.6);
        this.next[i] += e[1] + this.r() * (e[2] - e[1]);
      }
    });
  }
  oneShot(name, t, v, pan) {
    const cuts = this.W.fx && this.W.fx.cuts[name];
    if (!this.fx || !cuts || !cuts.length) return;
    const [at, dur] = cuts[Math.floor(this.r() * cuts.length)], ctx = this.ctx;
    const s = ctx.createBufferSource(), g = ctx.createGain(); s.buffer = this.fx; g.gain.value = v;
    s.playbackRate.value = 0.94 + this.r() * 0.12; // a little variety in pitch
    let node = s.connect(g);
    let p = null;
    if (ctx.createStereoPanner) { p = ctx.createStereoPanner(); p.pan.value = pan; node = node.connect(p); }
    node.connect(this.out);
    s.start(t, at, dur); s.onended = () => { s.disconnect(); g.disconnect(); if (p) p.disconnect(); };
  }
  pause() { if (!this.running) return; this.running = false; const t = this.ctx.currentTime; this.out.gain.cancelScheduledValues(t); this.out.gain.setTargetAtTime(0, t, 0.05); this.pausedAt = t; }
  resume() {
    if (this.running || this.stopped) return;
    const t = this.ctx.currentTime; this.running = true;
    // the beds kept playing silently while paused (cheap: a couple of sources); events skip the gap
    this.next = this.next.map((x) => Math.max(x, t + 0.2));
    for (const B of this.beds) if (B.next < t) { this.bedCopy(B, t, 0, 0.05); B.next = t + B.b.loop; }
    this.out.gain.cancelScheduledValues(t); this.out.gain.setTargetAtTime(1, t, 0.1);
  }
  stop(fade = 0.6) {
    if (this.stopped) return;
    this.stopped = true; this.running = false;
    const t = this.ctx.currentTime;
    this.out.gain.cancelScheduledValues(t); this.out.gain.setTargetAtTime(0, t, fade / 4);
    for (const B of this.beds) for (const x of B.live) try { x.s.stop(t + fade + 0.1); } catch (e) { /* stopped */ }
    setTimeout(() => { try { this.out.disconnect(); } catch (e) { /* gone */ } }, (fade + 2) * 1000);
  }
}
