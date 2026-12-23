// What the viewer shows. make(set, colour) resolves to { root, extra?, size, y } for set 'old' or 'new':
// size: about how wide it is in table units (sets the zoom), y: height to look at.
import { buildCar, syncCar, loadCarModel, disposeCar } from '../../js/cars.js';
import { PLAYER_COLORS } from '../../js/util.js';
import * as THREE from '../../vendor/three.bundle.js';
import { makeKit } from '../../js/kit.js';
import { Track } from '../../js/track.js';
import { PhysicsWorld } from '../../js/physics.js';
import { QUALITY } from '../../js/render.js';

export const world = async (id) => (await import(`../../js/worlds/${id}.js`)).default;
// A whole table as the game builds it, once with the old and once with the new objects.
const SHOWN_AT = { grund: 41, nile: 1.5 }; // seconds: a moment at which the trains, or the crocodile and the hippo, can be seen
const tables = new Map();
function table(id, set) {
  const key = `${id} ${set}`;
  if (!tables.has(key)) tables.set(key, (async () => {
    const def = await world(id), track = new Track(def.track.points, { width: def.track.width ?? 14 });
    const physics = new PhysicsWorld(track, { bounds: def.bounds, fallOffEdges: true, floorY: def.floorY ?? -70, offroad: null, gravity: 1 });
    const kit = makeKit({ scene: new THREE.Scene(), track, physics, quality: QUALITY.medium, seed: def.seed ?? 7 });
    kit.simpleProps = set === 'old'; await def.build(kit, {}); def.animate?.(SHOWN_AT[id] ?? 0, 0, { state: 'show', cars: [], onScreen: () => false, sound: {}, R: { camera: new THREE.PerspectiveCamera(), sun: {}, hemi: {} } });
    kit.group.updateMatrixWorld(true); return { kit, track };
  })());
  return tables.get(key);
}
const where = (at, kit, track) => { if (typeof at === 'function') return at(kit, track); if (Array.isArray(at)) return at; const p = track.place(at.s, at.off); return [p.x, p.z]; };
// Objects standing within r of a place on that table; at: [x, z], a place on the track, or a function (kit, track)
const thing = (world, group, id, name, at, r, size, y, base = 0.2, turn = 0) => ({
  id, name, group, size, y,
  async make(set) {
    const { kit, track } = await table(world, set), [x, z] = where(at, kit, track);
    const root = new THREE.Group(); root.rotation.y = turn; // turn: its good side to the camera
    // spills are built in place around the table's origin: their own middle counts
    const mid = (o) => { if (!o.isMesh || o.position.x || o.position.z) return o.position; o.geometry.computeBoundingSphere(); const b = o.geometry.boundingSphere; return b.radius < size ? b.center : o.position; };
    for (const o of kit.group.children) if (!o.isInstancedMesh && Math.hypot(mid(o).x - x, mid(o).z - z) < r) { const c = o.clone(); c.position.x -= x; c.position.z -= z; c.position.y -= base; root.add(c); }
    return { root };
  },
});
// The whole table, or (with a place) the camera at that place: for spills, cloth, whatever belongs to the ground, and
// tables whose light and instanced objects only work in place. az: look from there and don't turn (signs, facades).
const whole = (world, group, id, name, size, at = null, y = 0, az = null, el = null) => ({
  id, name, group, size, y, az, el, world, wide: true, spot: !!at,
  async make(set) { const { kit, track } = await table(world, set), [x, z] = at ? where(at, kit, track) : [0, 0]; return { root: kit.group, at: [x, z] }; },
});
const onTrack = (x, z, off) => (kit, track) => { const p = track.place(track.distTo(x, z).s, off); return [p.x, p.z]; };
const chick = (kit) => { const c = kit.group.children.find((o) => o.isGroup && Math.abs(o.scale.x - 1.15) < 1e-6); return [c.position.x, c.position.z]; };

const car = (id, name, size = 5.2, y = 0.8) => ({
  id, name, group: 'Vehicles', colors: true, size, y,
  async make(set, color) {
    if (set === 'new' && !(await loadCarModel(id))) throw new Error(`no model for ${id}`);
    const m = buildCar(id, PLAYER_COLORS[color], color + 1, set === 'old');
    syncCar(m, { x: 0, y: id === 'boat' ? 0.42 : 0, z: 0, angle: 0, w: 0, fwdSpeed: 0, speed: 0, airborne: false, vy: 0, groundSlope: 0, lastRamp: null, state: 'show', index: 0, throttle: 0, stun: 0, wheelSpin: 0.35, steerVis: 0.45, groundY: 0 }, 0);
    return { root: m.root, extra: m.shadow, dispose: () => disposeCar(m) };
  },
});

export const ASSETS = [
  car('sports', 'Sports car'), car('rally', 'Rally car'), car('drifter', 'Drifter'), car('formula', 'Formula car'), car('truck', 'Pickup', 5.6, 1.1),
  car('suv', 'SUV', 5.6, 1), car('monster', 'Monster truck', 6.4, 1.6), car('buggy', 'Buggy', 5.4, 1.1), car('rover', 'Mars rover', 5.6, 1.4), car('boat', 'Boat', 5.6, 1),
  car('hover', 'Hovercraft', 5.6, 1), car('bumper', 'Bumper car', 5.4, 1.4), car('snowmobile', 'Snowmobile', 5.2, 1),
  ...[['toast', 'Toast ramp', { s: 98, off: -3.2 }, 7, 14, 1.4], ['plate', 'Egg and toast', [-70, 14], 14, 34, 1], ['croissant', 'Croissant', [-34, 36], 3, 17, 1.6], ['strawberry', 'Strawberry', [-12, 18], 2, 8.4, 1.8],
    ['banana', 'Banana', [60, 40], 2, 23, 1.6], ['orange', 'Orange', [40, -22], 2, 8.6, 3.6], ['apple', 'Apple', [-40, -6], 2, 9.6, 4],
    ['chick', 'Clockwork chick', chick, 4, 9.5, 3.8, 0, 2.5], ['jamjar', 'Jam jar', [-7, -38], 10, 27, 4, 0.2, -1.5], ['napkin', 'Napkin and knife', [-100, 84], 4, 25, 1, 0], ['shakers', 'Salt and pepper', [138, -4], 5, 15, 4, 0], ['box', 'Cereal box', [-128, -86], 3, 50, 22, 0]].map((a) => thing('breakfast', 'Breakfast table', ...a)),
  ...[['bowl', 'Cereal bowl', 34, [58, 4], 4], ['milk', 'Spilt milk', 36, { s: 120, off: 0.5 }], ['jam', 'Spilt jam', 27, onTrack(-8, -8, -1)], ['honey', 'Spilt honey', 29, onTrack(-112, 48, 1.5)], ['cloth', 'Tablecloth', 46, [98, 32]]].map((a) => whole('breakfast', 'Breakfast table', ...a)),
  whole('breakfast', 'Breakfast table', 'breakfast', 'Whole table', 230),
  ...[['cars', 'Parked cars', 26, [-88, -27], 0.8], ['barriers', 'Barriers and cones', 20, [-88, -47], 0.6], ['ramp', 'Car park ramp', 36, [-104, 25], 1, 0.35, 0.6], ['core', 'Stairs and lifts', 26, [-52, -89], 4, 1.2, 0.45],
    ['kicker', 'Jump ramp', 30, [-20, -59], 1, 0.75], ['helipad', 'Helipad', 46, [80, -49], 3], ['aircon', 'Air conditioners', 17, [13, 9], 1], ['skylights', 'Skylights', 28, [79, 85], 1, -1.2], ['terrace', 'Roof terrace', 30, [7, 41], 1],
    ['hut', 'Stair hut', 17, [101, 14], 2, 0.6, 0.5], ['tower', 'Water tower', 18, [140, 80], 5, null, 0.35], ['mast', 'Aerial mast', 26, [158, -60], 10, null, 0.35], ['billboard', 'Billboard', 26, [44, 16], 6, 1.57, 0.3],
    ['skybar', 'Sky Bar sign', 30, [60, -96], 6, 1.57, 0.4], ['ramen', 'Ramen sign', 26, [-112, -96], 6, 1.57, 0.4], ['cat', 'Neon cat', 16, [34, -95], 6, 1.57, 0.4],
    ['puddle', 'Puddle', 16, (kit, track) => onTrack(-110, 42, 5.2)(kit, track), 0], ['asphalt', 'Wet asphalt', 46, [-60, 80], 0]].map((a) => whole('rooftop', 'Neon Rooftop', ...a)),
  whole('rooftop', 'Neon Rooftop', 'rooftop', 'Whole table', 360),
  ...[['gnome', 'Garden gnome', 26, [-76, -34], 7], ['tulips', 'Tulip bed', 44, [1, -22], 6], ['can', 'Watering can', 40, [70, -34], 5], ['mud', 'Mud', 24, { s: 484, off: 1.5 }], ['jump', 'Plank jump and puddle', 36, { s: 126, off: 0 }, 1],
    ['sandpit', 'Sandpit', 46, [-150, 19], 2], ['pots', 'Flower pots', 40, [-96, 56], 6], ['rocks', 'Rockery', 38, [90, 36], 2], ['birdbath', 'Bird bath', 30, [-114, -46], 7], ['hose', 'Garden hose', 34, [106, -6], 1], ['sprinkler', 'Sprinkler', 32, [-37, -16], 1],
    ['ladybird', 'Ladybird', 20, [58, 50], 1], ['snail', 'Snail', 16, [115, 20], 2], ['mushrooms', 'Mushrooms', 14, [-60, 60], 1], ['path', 'Path and stones', 34, { s: 60, off: 0 }], ['hedge', 'Hedge and lawn', 50, [-158, -50], 6]].map((a) => whole('garden', 'Garden', ...a)),
  whole('garden', 'Garden', 'garden', 'Whole table', 330),
  ...[['house', 'Gingerbread house', 34, [-44, -62], 5, 1.57], ['wafers', 'Wafer roofs', 40, [-24, -31], 4, 1.2, 0.6], ['church', 'Church', 62, [1, -62], 13, 1.57, 0.3], ['crossing', 'Toy train and level crossing', 36, [-62, -47], 2, 1.2, 0.6],
    ['road', 'Icing road and gumdrops', 34, { s: 60, off: 0 }], ['cocoa', 'Hot chocolate', 38, { s: 205, off: 1 }, 1, 1.2, 0.7], ['pond', 'Frozen pond', 50, [0, 50], 1, 1.2, 0.7], ['ice', 'Frozen puddle', 34, { s: 80, off: -2 }], ['jump', 'Ramp and gift box', 56, [-150, 10], 2, 0.4, 0.6],
    ['wreath', 'Advent wreath', 46, [78, 56], 6, 1.9, 0.5], ['tree', 'Christmas tree', 74, [-92, 12], 15, 1.2, 0.35], ['cake', 'Christmas cake', 38, [79, 10], 4, 1.3, 0.55], ['nutcracker', 'Nutcracker', 52, [-98, 50], 13, 0.6, 0.25], ['stollen', 'Stollen', 40, [-120, 30], 3, 0.3, 0.6],
    ['sleigh', 'Sleigh', 24, [-108, -64], 3, 1.2, 0.45], ['snowmen', 'Snowmen', 22, [-95, -32], 2, 0.6, 0.35]].map((a) => whole('gingerbread', 'Gingerbread Village', ...a)),
  whole('gingerbread', 'Gingerbread Village', 'gingerbread', 'Whole table', 360),
  ...[['cat', 'Sleeping cat', 46, [118, 6], 4, 1.7, 0.6], ['teddy', 'Teddy bear', 52, [-26, -34], 11, 1.3, 0.35], ['longneck', 'Long-neck dinosaur', 44, [84, 34], 7, 1.2, 0.4], ['trex', 'T-rex', 38, [-98, 4], 6, 1.2, 0.4],
    ['train', 'Wooden train', 46, [-156, 12], 2, 0.9, 0.55], ['book', 'Picture-book jump', 40, { s: 514, off: 0 }, 2, 1.3, 0.7], ['slime', 'Slime', 38, { s: 357, off: 1 }, 1, 1.2, 0.7], ['marbles', 'Marbles', 24, { s: 452, off: 0 }, 0, 1.2, 0.7],
    ['microcars', 'Little cars', 28, { s: 644, off: 0 }, 1, 1.2, 0.7], ['blocks', 'Letter blocks', 36, [87, -28], 8, 1.2, 0.4], ['chest', 'Toy chest', 80, [92, -84], 14, 1.45, 0.35], ['dollhouse', "Doll's house", 80, [152, -80], 18, 1.75, 0.3],
    ['lamp', 'Night light', 32, [-40, -78], 6, 1.65, 0.6], ['slippers', 'Bunny slippers', 44, [-94, 90], 3, 1.4, 0.7], ['sheepskin', 'Sheepskin', 50, [114, 76], 1, 1.4, 0.75], ['crayons', 'Crayons', 26, { s: 128, off: 0 }, 0, 1.2, 0.8]].map((a) => whole('toybox', 'Toy Box Mayhem', ...a)),
  whole('toybox', 'Toy Box Mayhem', 'toybox', 'Whole table', 360),
  ...[['mixer', 'Stand mixer', 48, [11, -78], 11, 1.35, 0.4], ['bowl', 'Mixing bowl', 32, [11, -27], 4, 1.45, 0.75], ['butterblock', 'Butter and knife', 34, [-26, 50], 2, 1.45, 0.7], ['cookies', 'Cookies on the rack', 50, [-72, 6], 2, 1.45, 0.8],
    ['dough', 'Tray of cookie dough', 58, [90, 5], 1, 1.45, 0.8], ['eggs', 'Egg box', 38, [96, -46], 2, 1.45, 0.7], ['flour', 'Bag of flour', 44, [138, 81], 4, 1.45, 0.7], ['pin', 'Rolling-pin jump', 56, [134, 6], 2, 1.45, 0.7],
    ['boards', 'Baking tray and boards', 78, [22, 71], 1, 1.45, 0.8], ['icing', 'Piped icing', 24, { s: 60, off: 6 }, 0, 1.45, 0.8], ['drift', 'Flour drift', 44, { s: 425, off: 13 }, 0, 1.45, 0.9], ['honey', 'Honey jar and honey', 34, [41, -29], 2, 1.45, 0.7],
    ['melted', 'Melted butter', 22, { s: 184, off: -4 }, 0, 1.45, 0.8], ['timer', 'Kitchen timer', 22, [148, -86], 2, 1.45, 0.6], ['cups', 'Measuring spoons', 28, [-60, -44], 1, 1.45, 0.8], ['cutters', 'Cutter and chocolate', 24, { s: 188, off: 6 }, 0, 1.45, 0.8],
    ['cases', 'Cake cases and brush', 40, [72, 46], 1, 1.45, 0.8], ['lemon', 'Lemons', 26, [-143, -8], 1, 1.45, 0.7]].map((a) => whole('butter', 'Butter Slide', ...a)),
  whole('butter', 'Butter Slide', 'butter', 'Whole table', 350),
  // Switchback Pass
  ...[['inn', 'Gasthof Kehre', 48, [-12, 34], 7, 1.45, 0.5], ['terrace', 'Terrace', 26, [-12, 41], 1, 1.35, 0.55], ['parking', 'Car park', 40, [-14, 50], 0, 1.45, 0.8], ['spruces', 'Spruces and larches', 54, [-40, -20], 6, 1.5, 0.6],
    ['forest', 'Forest', 70, { s: 455, off: 24 }, 4, 1.45, 0.85], ['cliff', 'Cliff and boulders', 70, [-20, -84], 28, 1.45, 0.6], ['gallery', 'Avalanche gallery', 62, { s: 480, off: 0 }, 5, 1.45, 0.75], ['lake', 'Mountain lake', 62, [96, 5], 0, 1.45, 0.85],
    ['boat', 'Jetty and rowing boat', 24, [93, -2], 0, 1.35, 0.65], ['station', 'Lift station', 34, [17, 36], 6, 1.2, 0.5], ['lift', 'Chairlift', 44, [28, -12], 16, 1.5, 0.5], ['stream', 'Stream', 38, [62, 26], 0, 1.45, 0.85],
    ['gorge', 'Gorge', 60, [40, 82], -8, 1.45, 0.8], ['view', 'Viewpoint', 20, [-15, 82], 1, 1.45, 0.65], ['tins', 'Paint tins and brush', 40, [-22, 124], -14, 1.45, 0.75]].map((a) => whole('pass', 'Switchback Pass', ...a)),
  whole('pass', 'Switchback Pass', 'pass', 'Whole table', 370),
  // Ten-Pin Drift
  ...[['pins', 'Pins', 64, [-82, -86], 14, 1.45, 0.45], ['shoe', 'Rental shoe', 34, [-72, 76], 3, 1.45, 0.65], ['houseball', 'House ball', 34, [-43, -44], 10, 1.45, 0.65], ['glove', 'Wrist glove', 26, [104, 8], 1, 1.45, 0.8],
    ['towel', 'Towel', 28, [40, -15], 1, 1.45, 0.75], ['rosin', 'Rosin bag', 18, [41, 74], 1, 1.45, 0.75], ['card', 'Score card and pencil', 24, [-93, 55], 0, 1.45, 0.85], ['oil', 'Lane oil', 24, { s: 122, off: -7 }, 0, 1.45, 0.85],
    ['bridge', 'Plank bridge', 60, [0, 45], 0, 1.45, 0.8], ['lying', 'Fallen pins', 60, [-82, -20], 6, 1.45, 0.7], ['return', 'Ball return', 60, [0, 160], 12, 1.45, 0.65], ['maple', 'Lane', 40, [-82, 28], 0, 1.45, 0.9]].map((a) => whole('bowling', 'Ten-Pin Drift', ...a)),
  whole('bowling', 'Ten-Pin Drift', 'bowling', 'Whole table', 340),
  // Crémant Curves
  ...[['village', 'Village street', 62, [-20, 34], 5, 1.45, 0.5], ['church', 'Church and fountain', 44, [8, 26], 8, 1.45, 0.45], ['winery', 'Winery', 30, [57, 35], 4, 1.45, 0.5], ['vines', 'Vines', 34, { s: 330, off: 14 }, 2, 1.45, 0.7], ['grapes', 'Grapes', 34, [-19, -8], 2, 1.45, 0.75],
    ['cheese', 'Cheese board', 44, [107, -3], 3, 1.45, 0.75], ['bread', 'Bread board', 44, [-126, -4], 3, 1.45, 0.8], ['pie', 'Riesling pie', 40, [73, -22], 2, 1.45, 0.7], ['corkscrew', 'Corkscrew and glass of red', 30, [-65, -51], 4, 1.45, 0.6], ['decanter', 'Decanter', 40, [-9, -26], 9, 1.45, 0.55],
    ['flutes', 'Crémant', 40, [42, -15], 10, 1.45, 0.5], ['wine', 'Spilt wine', 34, [-93, -27], 0, 1.45, 0.85], ['honey', 'Spilt honey', 32, [130, -13], 1, 1.45, 0.8], ['boat', 'Excursion boat', 60, [-105, 71], 1, 1.45, 0.75], ['napkin', 'Napkin, card and pencil', 60, [-82, 24], 0, 1.45, 0.85],
    ['corks', 'Corks and path', 30, { s: 128, off: 0 }, 0, 1.45, 0.8]].map((a) => whole('moselle', 'Crémant Curves', ...a)),
  whole('moselle', 'Crémant Curves', 'moselle', 'Whole table', 330),
  // Fouer Frenzy
  ...[['stalls', 'Waffles and hearts', 44, [-34, 51], 4, 1.57, 0.65], ['fritters', 'Potato fritters and gate', 46, [-84, 52], 5, 1.57, 0.6], ['midway', 'Midway', 54, [-26, -8], 5, 1.57, 0.8], ['fish', 'Fish stall and tables', 50, [-106, -5], 4, 1.57, 0.75], ['ducks', 'Hook-a-duck', 38, [8, -68], 4, 1.57, 0.5],
    ['target', 'Shooting gallery', 30, [104, -70], 4, 1.57, 1.0], ['swing', 'Chair-o-plane', 46, [-104, 29], 8, 1.57, 0.45], ['carousel', 'Carousel', 40, [-55, -9], 6, 1.57, 0.32], ['octopus', 'Octopus', 54, [112, 42], 6, 1.57, 0.6], ['wheel', 'Ferris wheel', 74, [108, -2], 20, 1.57, 0.35], ['mouse', 'Wild mouse', 44, [58, -28], 5, 1.57, 0.5],
    ['march', 'Sheep, musicians and caravans', 48, [-46, 87], 2, 1.57, 0.65], ['tent', 'Beer tent', 58, [56, -76], 5, 1.57, 0.5], ['tree', 'Chestnut trees', 44, [22, 16], 7, 1.57, 0.5], ['floss', 'Molten candy floss', 34, [-22, -14], 0, 1.57, 0.85], ['riesling', 'Spilt Riesling', 40, [-130, 12], 0, 1.57, 0.85],
    ['visitors', 'Visitors and litter', 26, [-36, 44], 2, 1.57, 0.7]].map((a) => whole('fouer', 'Fouer Frenzy', ...a)),
  whole('fouer', 'Fouer Frenzy', 'fouer', 'Whole table', 330),
  // Grund Prix
  ...[['street', 'Town houses and shops', 40, [-16, 66], 4, 1.45, 0.55], ['cottages', 'Cottages', 44, [-30, 88], 3, -1.6, 0.6], ['cafes', 'Cafés on the Rives', 34, [52, -77], 3, 1.45, 0.55], ['train', 'Tourist train', 24, [58, -67], 1, 1.45, 0.6], ['railcar', 'Railcar on the viaduct', 40, [105, -28], 12, 0.5, 0.55],
    ['abbey', 'Neimënster abbey', 60, [-72, -4], 4, 1.45, 0.75], ['clausen', 'St Cunegonde and its houses', 54, [60, 10], 4, 1.45, 0.75], ['barracks', 'Barracks on the Rham', 48, [60, 60], 10, 1.45, 0.65], ['tower', 'Hairpin tower', 44, [24, 10], 8, 1.45, 0.7], ['glue', 'Spilt glue and brush', 34, [62, 78], 8, 1.45, 0.85],
    ['river', 'Alzette and ford', 50, [118, -50], 0, 1.45, 0.75], ['weir', 'Weir', 34, [104, -45], 0, 1.45, 0.7], ['trees', 'Trees, bushes and a hedge', 44, [-88, 46], 3, 1.45, 0.6], ['bock', 'Castle bridge and rock', 60, [0, -66], 6, 1.45, 0.6]].map((a) => whole('grund', 'Grund Prix', ...a)),
  whole('grund', 'Grund Prix', 'grund', 'Whole table', 360),
  // Old Town Jigsaw
  ...[['palace', 'Palace and guard', 50, [45, -36], 4, 1.45, 0.5], ['cathedral', 'Cathedral', 62, [13, -10], 9, 1.45, 0.4], ['lady', 'Golden lady', 60, [-79, 3], 11, 1.45, 0.3], ['market', 'Market and horseman', 44, [-79, -30], 3, 1.45, 0.65], ['corniche', 'Houses on the Corniche', 40, [126, -50], 4, 0.9, 0.55],
    ['bock', 'Bock and turret', 40, [134, -62], 4, 1.45, 0.6], ['fountain', 'Fountain and flowers', 32, [12, 72], 1, 1.45, 0.7], ['duchess', 'Grand duchess', 32, [23, -53], 2, 1.45, 0.6], ['houses', 'Rue Chimay', 28, [-33, -8], 3, 1.45, 0.55], ['trees', 'Trees, parasols and people', 36, [-78, 10], 2, 1.45, 0.55],
    ['coffee', 'Spilt coffee', 34, [139, -24], 0, 1.45, 0.85], ['cup', 'Cup and spoon', 30, [140, -4], 2, 1.45, 0.6], ['glasses', 'Glasses on the lid', 30, [113, 72], 3, 1.45, 0.75], ['bridge', 'Adolphe bridge', 50, [-106, 26], 2, 1.45, 0.6]].map((a) => whole('oldtown', 'Old Town Jigsaw', ...a)),
  whole('oldtown', 'Old Town Jigsaw', 'oldtown', 'Whole table', 340),
  // Giza Sandpit
  ...[['pyramids', 'Pyramids', 90, [-30, -46], 6, 1.45, 0.6], ['sphinx', 'Sphinx', 44, [-46, -26], 4, 1.45, 0.5], ['castle', 'Sand castle', 34, [-4, 27], 3, 1.45, 0.55], ['oasis', 'Oasis and boat', 46, [62, 4], 1, 1.45, 0.75],
    ['camels', 'Camel caravan', 44, [-50, 40], 2, 1.45, 0.55], ['can', 'Watering can and mud', 44, [-10, -98], 4, 1.45, 0.6], ['river', 'River and jump', 50, [30, -79], 0, 1.45, 0.8], ['road', 'Road and shells', 26, { s: 60 }, 0.4, 1.45, 0.75]].map((a) => whole('giza', 'Giza Sandpit', ...a)),
  whole('giza', 'Giza Sandpit', 'giza', 'Whole table', 330),
  // Nile Cruise
  ...[['temple', 'Temple', 66, [-88, -90], 8, 1.45, 0.5], ['colossus', 'Seated colossus', 26, [-96.6, -91], 8, 1.45, 0.35], ['cataract', 'Cataract', 60, { s: 540 }, 0, 1.45, 0.85], ['harbour', 'Harbour and feluccas', 50, { s: 226 }, 2, 1.45, 0.75], ['croc', 'Crocodile', 22, { s: 72 }, 0, 1.45, 0.7],
    ['hippo', 'Hippo', 30, { s: 800 }, 0, 1.45, 0.7], ['village', 'Village', 40, [60, 38], 2, 1.45, 0.65], ['quarry', 'Quarry with obelisk', 58, [150, 0], 5, 1.45, 0.7], ['bank', 'River bank', 34, { s: 20 }, 0, 1.45, 0.75]].map((a) => whole('nile', 'Nile Cruise', ...a)),
  whole('nile', 'Nile Cruise', 'nile', 'Whole table', 400),
  // Pharaoh's Tomb
  ...[['treasury', 'Treasury', 22, [64, -1], 1, 1.35, 0.85], ['king', 'Sarcophagus and jars', 22, [-104, -43], 8, 1.45, 0.85], ['door', 'Stone door', 30, [60, 62], 6, 1.25, 0.8], ['boat', 'Solar boat', 36, [26, 41], 3, 1.5, 0.95], ['embalmers', 'Embalmers', 24, [-76, 41], 3, 1.5, 0.95],
    ['army', 'Servant figures', 24, [2, -1], 3, 1.5, 0.95], ['scarab', 'Great scarab', 24, [45, -44], 6, 1.5, 0.95], ['cats', 'Cat goddess', 24, [80, -44], 6, 1.5, 0.95], ['camp', 'Camp of the diggers', 20, [-22, -44], 9, 1.45, 0.8], ['passage', 'Passage', 34, { s: 30 }, 1, 1.45, 0.8]].map((a) => whole('tomb', "Pharaoh's Tomb", ...a)),
  whole('tomb', "Pharaoh's Tomb", 'tomb', 'Whole table', 330),
  ...[['temple', 'Royal temple', 110, [0, -72], 6, 1.45, 0.65], ['kings', 'Seated kings', 40, [0, -44], 5, 1.45, 0.6], ['avenue', 'Avenue of sphinxes', 44, [73, -31], 1, 1.45, 0.65], ['stairway', 'New tomb with stairway and spoil railway', 44, [36, 28], 1, 1.45, 0.75],
    ['camp', 'Camp of the archaeologists', 70, [102, -78], 1, 1.45, 0.75], ['trench', 'Excavation with mosaic', 24, [88, -96.5], 0, 1.45, 0.8], ['grid', 'Excavation grid', 34, [-82, 31], 0, 1.45, 0.75], ['house', 'Expedition house', 28, [-112, 53], 1, 1.45, 0.7],
    ['head', 'Colossal head', 18, [76, 30], 2, 1.4, 0.5], ['cliff', 'Cliffs and tomb door', 50, [-90, -108], 6, 1.45, 0.6], ['ravine', 'Ravine and jump', 50, [-159, -30], 0, 1.45, 0.7], ['pond', 'Pond with palms (new)', 44, [8, 61], 0, 1.45, 0.7],
    ['ruin', 'Ruined temple (new)', 36, [-77, 62], 1, 1.45, 0.7], ['caravan', 'Caravan (new)', 34, [68, 70], 0, 1.45, 0.65]].map((a) => whole('valley', 'Sandstorm Valley', ...a)),
  whole('valley', 'Sandstorm Valley', 'table', 'Whole table', 360),
  ...[['start', 'Start, tape measure and level', 70, [-90, 66], 1, 1.45, 0.75],
    ['vise', 'Vise and file', 52, [-86, -68], 0, 1.45, 0.7],
    ['paint', 'Paint cans, lid and brush', 58, [-118, -20], 0, 1.45, 0.75],
    ['hammer', 'Hammer, mug and nails', 56, [-110, 33], 1, 1.4, 0.75],
    ['sockets', 'Socket set', 48, [-18, -40], 0, 1.45, 0.9],
    ['drill', 'Cordless drill, battery and bits', 52, [64, -42], 0, 1.45, 0.8],
    ['jump', 'Plank jump and spilled screws', 52, [35, -78], 0, 1.45, 0.65],
    ['oil', 'Oil can and spill', 46, [118, -55], 1, 1.45, 0.8],
    ['plane', 'Block plane, shavings and glue', 52, [114, 38], 1, 1.45, 0.75],
    ['saw', 'Hand saw, hole saw and sawdust', 62, [50, 76], 0, 1.45, 0.75],
    ['clamp', 'F-clamp', 40, [12, -58], 0, 1.45, 0.9],
    ['wall', 'Tool wall', 130, [-60, -98], 18, 1.5, 0.2],
    ['radio', 'Radio and socket strip', 62, [125, -94], 6, 1.45, 0.35]].map((a) => whole('workshop', 'Workbench Rally', ...a)),
  whole('workshop', 'Workbench Rally', 'table', 'Whole table', 350),
  ...[['start', 'Start, agenda and latte', 66, [-96, 72], 1, 1.45, 0.75],
    ['phone', 'Conference phone', 44, [-29, 12], 1, 1.45, 0.8],
    ['laptop', 'Laptop and presenter’s remote', 62, [86, -80], 6, 1.45, 0.6],
    ['carafe', 'Water carafe and tumblers', 52, [110, 12], 6, 1.45, 0.75],
    ['mints', 'Bowl of mints', 32, [-26, 50], 1, 1.45, 0.85],
    ['muffin', 'Muffin, tablet and pen', 56, [74, 8], 1, 1.45, 0.8],
    ['plants', 'Succulents', 46, [-104, 4], 2, 1.45, 0.85],
    ['folder', 'Leather folder and pen', 44, [-104, 36], 1, 1.45, 0.9],
    ['files', 'Files and spilled paper clips', 74, [-118, -76], 8, 1.45, 0.55],
    ['orchid', 'Coffee jug, reports and orchid', 84, [-36, -86], 16, 1.45, 0.4],
    ['jump', 'Report ramp and closed laptop', 60, [18, -52], 1, 1.45, 0.7],
    ['coffee', 'Spilled espresso', 46, [-62, -20], 1, 1.45, 0.8],
    ['watch', 'Wristwatch', 24, [97, 29], 0, 1.45, 0.9],
    ['chair', 'Leather chairs', 130, [10, 112], 0, 1.45, 0.45]].map((a) => whole('boardroom', 'Quarterly Review', ...a)),
  whole('boardroom', 'Quarterly Review', 'table', 'Whole table', 370),
  ...[
    ['rover road', 'Rover road and landing lights', 44, [-52, 74], 0, 1.5, 0.62],
    ['lander', 'Lander and astronauts', 26, [68, 3], 3, 1.45, 0.42],
    ['habitat', 'Greenhouse dome', 25, [82, -36], 2, 1.45, 0.5],
    ['module', 'Living quarters', 22, [96, -35], 2, 1.4, 0.42],
    ['solar', 'Solar array', 22, [112, -22], 1, 1.45, 0.55],
    ['oldrover', 'Old rover', 15, [38.0, 39.3], 1, 1.4, 0.45],
    ['drone', 'Helicopter drone', 13, [-34, -34], 2, 1.45, 0.4],
    ['shell', 'Back shell of the landing capsule', 16, [89, 33], 1, 1.2, 0.45],
    ['hole', 'Lava tube and cairn', 26, [-38, 23], 0, 1.45, 0.6],
    ['rocks', 'Basalt rocks', 24, [-70, -13], 0, 1.45, 0.5],
    ['meteorite', 'Iron meteorite', 11, [-82, 38], 0.5, 1.45, 0.5],
    ['placard', 'Placard', 20, [104, 92], 1, 1.5, 0.6],
    ['things', 'Glue, brush and paint', 15, [150, 92.5], 0.5, 1.5, 0.55]].map((a) => whole('mars', 'Mars Rover Run', ...a)),
  whole('mars', 'Mars Rover Run', 'table', 'Whole table', 330),
  ...[['train', 'Steam train', 26, [-21, 42], 2, 1.25, 0.35], ['station', 'Station', 44, [-47, 54], 3, 1.45, 0.45], ['platform', 'Platform', 24, [-30, 47], 2, 1.45, 0.5], ['church', 'Church', 50, [17, -14], 8, 1.1, 0.4],
    ['village', 'Village', 46, [-35, -8], 3, 1.45, 0.6], ['farm', 'Farm', 48, [90, 8], 3, 1.45, 0.6], ['tractor', 'Tractor', 15, [90, 8], 1.4, 0.35, 0.75], ['cows', 'Cows and fence', 24, [118, 10], 1, 1.45, 0.5],
    ['crossing', 'Level crossing', 30, [-5, -34], 2, 1.35, 0.55], ['viaduct', 'Viaduct', 46, [-62, -67], 2, 1.35, 0.3], ['tunnel', 'Road tunnel', 38, [113, -54], 5, 0.75, 0.3], ['mud', 'Mud on the road', 26, [117, 48], 0, 1.4, 0.75], ['works', 'Road works', 30, [134, -38], 1, 1.8, 0.6],
    ['lake', 'Lake and boat', 26, [-68, 2], 0, 1.5, 0.5], ['trees', 'Trees', 40, [-128, 48], 4, 1.45, 0.45], ['controls', 'Control panel and transformer', 40, [130, 88], 2, 1.45, 0.65], ['mug', 'Mug, box and tweezers', 32, [-140, 87], 3, 1.45, 0.55]].map((a) => whole('railway', 'Branch Line Bash', ...a)),
  whole('railway', 'Branch Line Bash', 'table', 'Whole table', 330),
  ...[['bumpers', 'Pop bumpers', 40, [71, -3], 3, 1.45, 0.65], ['flippers', 'Flippers and drain', 58, [-104, 0], 1, 1.45, 0.85], ['rocket', 'Rocket', 48, [20, -3], 8, 1.45, 0.7], ['sling', 'Slingshot', 28, [-57, -24], 2, 1.0, 0.45],
    ['targets', 'Drop targets', 26, [-25, -3], 2, 2.9, 0.6], ['ramp', 'Jump ramp', 30, [54, 51], 2, 1.45, 0.8], ['spinner', 'Spinner', 28, [55, -58], 5, 1.1, 0.4], ['lanes', 'Top lanes', 40, [130, 0], 3, 2.6, 0.5],
    ['saturn', 'Planet in the corner', 24, [143, -68], 8, 1.9, 0.45], ['plunger', 'Plunger and shooter lane', 34, [-140, 69], 2, 0.9, 0.95], ['posts', 'Posts and lamps', 24, [-42, -10], 2, 1.45, 0.55], ['road', 'Road and lamps', 34, [22, -42], 0, 1.45, 0.95],
    ['arcade', 'Machines in the arcade', 118, [40, -205], -46, 1.2, 0.6]].map((a) => whole('pinball', 'Pinball Wizard', ...a)),
  whole('pinball', 'Pinball Wizard', 'table', 'Whole table', 380),
 ...[['burner', 'Bunsen burner', 34, [40, -84], 6, 1.4, 0.45], ['foam', 'Elephant toothpaste', 52, [-9, -20], 6, 1.45, 0.55], ['stirrer', 'Magnetic stirrer', 64, [-78, -66], 2, 1.45, 0.75], ['rack', 'Test tube racks', 44, [130, -6], 3, 1.5, 0.55], ['tripod', 'Tripod and gas column', 46, [66, -42], 7, 1.45, 0.4],
    ['slime', 'Slime', 40, [103, -62], 1, 1.45, 0.65], ['acid', 'Notebook jump and acid', 52, [-140, 6], 1, 1.45, 0.75], ['balance', 'Balance', 40, [-12, 41], 4, 1.45, 0.55], ['notes', 'Lab notebook and mortar', 54, [62, 32], 1, 1.45, 0.65], ['tips', 'Pipette tips', 32, [-100, 2], 3, 1.45, 0.5],
    ['goggles', 'Safety goggles', 28, [-62, 34], 2, 1.35, 0.55], ['vortex', 'Stirrer and bottles', 46, [-14, -84], 6, 1.45, 0.4], ['sink', 'Sink and tap', 48, [-146, -82], 6, 1.4, 0.45], ['funnel', 'Filter stand', 50, [92, -28], 11, 1.45, 0.35], ['wash', 'Wash bottle', 34, [100, 36], 8, 1.45, 0.4]].map((a) => whole('chemlab', 'Reaction Rally', ...a)),
 whole('chemlab', 'Reaction Rally', 'table', 'Whole table', 330),
  ...[['pumpkin', 'Big carved pumpkin', 54, [96, 14], 8, 1.4, 0.45], ['pumpkins', 'Small pumpkin and cauldron', 34, [-126, 94], 2, 1.5, 0.75], ['dining', 'Dining room and candle wax', 42, [-64, -48], 4, 1.5, 0.6], ['piano', 'Raven and piano', 60, [-116, -46], 3, 1.45, 0.75], ['clock', 'Grandfather clock', 46, [-134, -80], 10, 1.4, 0.45],
    ['fire', 'Fireplace', 40, [-20, -46], 4, 1.5, 0.5], ['kitchen', 'Kitchen', 44, [22, -42], 4, 1.5, 0.6], ['bed', 'Four-poster bed', 44, [-62, -84], 12, 1.5, 0.5], ['nursery', 'Nursery', 46, [-22, -72], 11, 1.5, 0.6], ['library', 'Library', 48, [20, -76], 13, 1.5, 0.5],
    ['trunk', 'Trunk', 60, [40, 46], 8, 1.4, 0.5], ['jack', 'Jack-in-the-box and dust sheet', 54, [-48, 50], 6, 1.4, 0.5], ['cat', 'Cat and books', 42, [-104, 48], 6, 1.4, 0.45], ['bear', 'Teddy bear and sweets', 42, [-10, 60], 2, 1.5, 0.75], ['dummy', "Dressmaker's dummy", 74, [60, -34], 18, 1.3, 0.35],
    ['hat', "Witch's hat and fairy lights", 34, [50, 95], 1, 1.5, 0.75]].map((a) => whole('dollhouse', 'Haunted Dollhouse', ...a)),
  whole('dollhouse', 'Haunted Dollhouse', 'table', 'Whole table', 330),
  ...[['cock', 'Balance wheel and cock', 44, [-62, 42], 5, 1.5, 0.8], ['fork', 'Pallet fork and jewels', 34, [-40, 62], 5, 1.5, 0.8], ['drivers', 'Screwdriver stand', 62, [-145, -82], 13, 1.5, 0.45], ['oil', 'Oil pot, dome and oiler', 46, [-121, -58], 2, 1.5, 0.7], ['slick', 'Watch oil on the road', 44, [-150, -22], 0, 1.5, 0.85],
    ['loupe', 'Eyeglass and tweezers', 40, [102, -36], 4, 1.5, 0.6], ['anvil', 'Staking block', 34, [110, -60], 2, 1.5, 0.7], ['tray', 'Parts tray', 36, [76, -24], 1, 1.5, 0.85], ['case', 'Pocket watch case', 56, [84, 34], 1, 1.5, 0.85], ['hands', 'Watch hands', 40, [156, -50], 0, 1.5, 0.95],
    ['crown', 'Winding crown', 44, [-28, -96], 6, 1.5, 0.5], ['holder', 'Movement holder', 34, [70, 88], 1, 1.5, 0.75], ['brush', 'Brush and screwdriver', 44, [24, 86], 1, 1.5, 0.8], ['blower', 'Dust blower and putty', 50, [52, -93], 4, 1.5, 0.5], ['lamp', 'Magnifier lamp', 120, [-46, -108], 38, 1.5, 0.25]].map((a) => whole('watchmaker', "Watchmaker's Bench", ...a)),
  whole('watchmaker', "Watchmaker's Bench", 'table', 'Whole table', 330),
  ...[['mug', 'Pen mug', 56, [-30, -5], 6, 1.5, 0.5], ['lamp', 'Desk lamp', 110, [-31, -90], 26, 1.5, 0.25], ['books', 'Books', 70, [80, -34], 4, 1.5, 0.5], ['notebook', 'Notebook', 64, [-88, 8], 1, 1.5, 0.85], ['calculator', 'Calculator', 34, [52, 34], 1, 1.5, 0.85], ['phone', 'Phone', 40, [74, 4], 1, 1.5, 0.85], ['case', 'Pencil case and coloured pencils', 60, [4, 56], 1, 1.5, 0.75], ['scissors', 'Scissors', 40, [26, -18], 1, 1.5, 0.85], ['gluestick', 'Glue stick', 40, [-36, -49], 2, 1.5, 0.6], ['eraser', 'Eraser and coins', 34, [-66, 40], 1, 1.5, 0.75], ['compass', 'Compass', 46, [134, 80], 1, 1.5, 0.75], ['fan', 'Desk fan', 64, [113, -6], 10, 1.5, 0.3], ['ink', 'Spilt ink', 54, [38, 68], 1, 1.5, 0.85], ['glue', 'Glue bottle and puddle', 60, [-136, -2], 1, 1.5, 0.8]].map((a) => whole('desk', 'Homework Hustle', ...a)),
  whole('desk', 'Homework Hustle', 'table', 'Whole table', 330),
  ...[['ducks', 'Rubber ducks', 50, [18, -55], 3, 1.5, 0.6], ['tug', 'Toy tug', 36, [-32, -48], 3, 1.5, 0.6], ['bomb', 'Bath bomb', 32, [-14, -44], 3, 1.5, 0.7], ['foam', 'Bath foam', 34, [52, -62], 2, 1.5, 0.7], ['bubbly', 'Spilt bubble bath', 56, [74, 30], 2, 1.5, 0.75], ['soap', 'Soap and lather', 50, [-20, 30], 2, 1.5, 0.75], ['roll', 'Toilet roll', 46, [4, 52], 5, 1.5, 0.6], ['paste', 'Toothbrush and toothpaste', 44, [48, 50], 2, 1.5, 0.75], ['sponge', 'Sponge and bath pouf', 56, [101, -20], 3, 1.5, 0.65], ['cups', 'Stacking cups', 50, [137, 78], 3, 1.5, 0.65], ['slippers', 'Slippers', 46, [-108, 47], 3, 1.5, 0.75], ['shampoo', 'Shampoo', 56, [96, -88], 9, 1.5, 0.4], ['basket', 'Laundry basket', 130, [-120, -124], 28, 1.5, 0.3], ['grate', 'Drain', 30, [-39, -8], 0, 1.5, 0.85]].map((a) => whole('bathroom', 'Bath Time Overflow', ...a)),
  whole('bathroom', 'Bath Time Overflow', 'table', 'Whole table', 330),
  ...[['rack', 'Balls and triangle', 60, [-76, 0], 2, 1.5, 0.8], ['pocketc', 'Corner pocket', 40, [-129, 64], 3, 1.5, 0.8], ['pockets', 'Side pocket', 40, [0, -65], 3, 1.5, 0.8], ['cola', 'Spilt cola', 46, [-50, -50], 1, 1.5, 0.8], ['chalk', 'Cue chalk', 26, [-121, -10], 1, 1.5, 0.7], ['pad', 'Score pad and pencil', 34, [-110, 54], 1, 1.5, 0.8], ['glass', 'Glass of ale', 44, [46, -72], 8, 1.5, 0.5], ['bowl', 'Bowl of peanuts', 34, [-46, -72], 5, 1.5, 0.7], ['bridge', 'Cue rest', 40, [122, -44], 1, 1.5, 0.8], ['keys', 'Keys', 24, [-112, -50], 0, 1.5, 0.8], ['crown', 'Bottle top', 18, [118, 57], 0, 1.5, 0.7], ['stool', 'Bar stool', 110, [171, -24], -10, 1.5, 0.6]].map((a) => whole('pool', 'Corner Pocket', ...a)),
  whole('pool', 'Corner Pocket', 'table', 'Whole table', 330),
  ...[['castle', 'Sandcastle', 46, [-16, 42], 4, 1.5, .6],
['lighthouse', 'Lighthouse and palm', 46, [-98, 19], 8, 1.5, .55],
['sluice', 'Sluice gates', 46, [14, -64], 6, 3.1, .5],
['wheel', 'Water wheel', 40, [60, -71], 5, 1.2, .4],
['truck', 'Tipper truck', 30, [20, -44], 3, 1.5, .6],
['soap', 'Bubble mixture', 28, [30, -10], 3, 1.5, .7],
['raft', 'Ramp raft', 32, [16, 24], 1, 1.5, .6],
['ducks', 'Ducks and beach ball', 44, [-112, -28], 1, 1.5, .7],
['crab', 'Crab and starfish', 26, [122, 44], 2, 1.5, .75],
['sieve', 'Sieve', 32, [10, -6], 3, 1.5, .7],
['bucket', 'Bucket and spade', 44, [-122, -80], 5, 1.5, .7],
['can', 'Watering can', 48, [-150, -32], 9, 1.5, .55],
['shades', 'Sunglasses', 28, [-8, 96], 4, 1.5, .8],
['frisbee', 'Frisbee', 34, [151, 42], 5, 1.5, .8],].map((a) => whole('watertable', 'Splash Lagoon Regatta', ...a)),
  whole('watertable', 'Splash Lagoon Regatta', 'table', 'Whole table', 330),
  ...[['bullet', 'Bullet train tray', 42, [-7, -88], 2, 1.4, .45],
    ['nigiri', 'Plates on the belt', 40, [64, -32], 2, 1.45, .8],
    ['cups', 'Tea, soy and leaf dish', 45, [107, 56], 2, 1.45, .6],
    ['sake', 'Sake set', 40, [108, -44], 4, 1.4, .5],
    ['towel', 'Towel and tea cup', 42, [105, -22], 2, 1.4, .6],
    ['rice', 'Rice tub', 70, [-155, -60], 3, 1.35, .6],
    ['board', 'Cutting board', 55, [-112, -92], 2, 1.45, .6],
    ['geta', 'Serving board', 55, [-150, -98], 3, 1.45, .55],
    ['maki', 'Rolling mat', 50, [-86, -84], 2, 1.45, .6],
    ['wasabi', 'Wasabi and grater', 45, [-72, -103], 2, 1.45, .6],
    ['tablet', 'Order tablet', 50, [38, 64], 5, 1.45, .4],
    ['bamboo', 'Bamboo and sauces', 65, [-72, -6], 7, 1.45, .4],
    ['masu', 'Sake cup and bottle', 50, [63, -101], 5, 1.5, .35]].map((a) => whole('sushi', 'Sushi Express', ...a)),
  whole('sushi', 'Sushi Express', 'table', 'Whole table', 330),
  ...[['armbase', 'Tone arm', 44, [-97, -3], 3, 1.45, .55],
['mixknob', 'Mixer knobs and faders', 50, [0, 4], 1, 1.45, .75],
['spkfront', 'Loudspeaker', 80, [64, -98], 22, 1.45, .25],
['lapbase', 'Laptop on its stand', 60, [0, -48], 12, 1.35, .45],
['crate', 'Record crate', 75, [-167, -117], 14, 1.2, .45],
['recbag', 'Record bag', 75, [168, -4], 8, 2.4, .5],
['headphones', 'Headphones', 42, [-80, 38], 4, 1.45, .6],
['canends', 'Energy drink', 34, [79, 14], 5, 1.45, .5],
['straw', 'Spilt cocktail', 46, [5, 41], 2, 1.45, .65],
['usbtin', 'Tin of USB sticks', 18, [32, 20], 1.5, 1.45, .5],
['plugcase', 'Earplug case', 18, [-32, 20], 1, 1.45, .5],
['taperoll', 'Cloth tape and marker', 34, [143, -68], 1.5, 1.45, .5],
['adapter', 'Adapter for 45s', 16, [-139, -66], .5, 1.45, .6],
['recbrush', 'Record brush', 22, [-96, -48], 1, 1.45, .5]].map((a) => whole('vinyl', 'Vinyl Frenzy', ...a)),
  whole('vinyl', 'Vinyl Frenzy', 'table', 'Whole table', 330),
  ...[['archtop', 'Proscenium and curtains', 190, [0, -80], 28, 1.45, .2],
['cottage', 'The turning set', 80, [-20, -2], 6, 1.45, .5],
['streetlamp', 'Street lamp', 45, [-20, 27], 6, 1.45, .4],
['bigbag', 'Swinging sandbag', 55, [-132, -48], 6, 1.45, .5],
['throne', 'Throne', 44, [58, -46], 5, 1.45, .45],
['gpiano', 'Grand piano', 44, [-62, -46], 4, 1.45, .45],
['chaise', 'Chaise longue', 36, [62, 37], 3, 1.45, .5],
['crail', 'Costume rail', 42, [104, 33], 4, 1.45, .4],
['proptable', 'Prop table', 34, [-108, -48], 4, 1.45, .5],
['ctrunk', 'Costume trunk', 32, [-76, 39], 2, 1.45, .5],
['hatbox', 'Hat boxes and stage blood', 42, [40, 34], 3, 1.45, .6],
['smdesk', "Stage manager's desk", 30, [-144, 64], 3, 1.45, .5],
['roadcase', 'Flight cases and lights', 55, [152, 70], 5, 1.9, .5],
['timp', 'Orchestra pit', 70, [-95, 80], -9, 1.45, .65],
['trapsign', 'Trap room', 50, [63, -62], 4, 1.45, .5]].map((a) => whole('stage', 'Opening Night', ...a)),
  whole('stage', 'Opening Night', 'table', 'Whole table', 330),
  ...[['boulder', 'Rolling boulder', 60, [-15, -14], 9, 1.45, .6],
['beacon', 'Warning lamps and stones', 36, [5, 20], 5, 1.45, .5],
['craft2', 'Bridge of craft sticks', 40, [-36, -3], 5, 1.45, .45],
['trex', 'Toy T. rex', 55, [58, 52], 8, 1.45, .4],
['phouse3', 'Card houses', 48, [68, -10], 3, 1.45, .45],
['trunk', 'Sponge trees', 30, [78, 18], 4, 1.45, .4],
['sodabox', 'Baking soda', 52, [82, -36], 7, 1.45, .45],
['goggles', 'Safety goggles', 36, [90, -14], 2, 1.45, .55],
['potclock', 'Potato clock', 44, [-100, 14], 3, 1.45, .5],
['rosette', 'First prize', 36, [-46, 64], 1, 1.45, .7],
['magnifier', 'Magnifying glass', 38, [32, 46], 1, 1.45, .6],
['jarbrush1', 'Brushes, palette and glue', 60, [124, 32], 4, 1.45, .5],
['dropper', 'Paint bottles', 28, [-95, -30], 3, 1.45, .45],
['vcap', 'Spilt vinegar', 60, [140, 78], 2, 1.45, .6],
['towelroll', 'Paper towels', 66, [94, -88], 4, 1.45, .6],
['clipboard', "Judge's clipboard", 48, [-140, 74], 1, 1.45, .6]].map((a) => whole('volcano', 'Eruption!', ...a)),
  whole('volcano', 'Eruption!', 'table', 'Whole table', 330),
];
