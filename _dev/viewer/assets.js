// What the viewer shows. make(set, colour) resolves to { root, extra?, size, y } for set 'old' or 'new':
// size: about how wide it is in table units (sets the zoom), y: height to look at.
import { buildCar, syncCar, loadCarModel, disposeCar } from '../../js/cars.js';
import { PLAYER_COLORS } from '../../js/util.js';
import * as THREE from '../../vendor/three.bundle.js';
import { makeKit } from '../../js/kit.js';
import { Track } from '../../js/track.js';
import { PhysicsWorld } from '../../js/physics.js';
import { QUALITY } from '../../js/render.js';

// A whole table as the game builds it, once with the old and once with the new objects.
const tables = new Map();
function table(id, set) {
  const key = `${id} ${set}`;
  if (!tables.has(key)) tables.set(key, (async () => {
    const def = (await import(`../../js/worlds/${id}.js`)).default, track = new Track(def.track.points, { width: def.track.width ?? 14 });
    const physics = new PhysicsWorld(track, { bounds: def.bounds, fallOffEdges: true, floorY: def.floorY ?? -70, offroad: null, gravity: 1 });
    const kit = makeKit({ scene: new THREE.Scene(), track, physics, quality: QUALITY.medium, seed: def.seed ?? 7 });
    kit.simpleProps = set === 'old'; await def.build(kit, {}); def.animate?.(0, 0, { state: 'show', onScreen: () => false, sound: {} });
    kit.group.updateMatrixWorld(true); return { kit, track };
  })());
  return tables.get(key);
}
// Objects standing within r of (x, z) on that table; at: a place on the track instead of x, z
const thing = (world, group, id, name, at, r, size, y, base = 0.2) => ({
  id, name, group, size, y,
  async make(set) {
    const { kit, track } = await table(world, set), [x, z] = Array.isArray(at) ? at : [track.place(at.s, at.off).x, track.place(at.s, at.off).z];
    const root = new THREE.Group();
    // spills are built in place around the table's origin: their own middle counts
    const mid = (o) => { if (!o.isMesh || o.position.x || o.position.z) return o.position; o.geometry.computeBoundingSphere(); const b = o.geometry.boundingSphere; return b.radius < size ? b.center : o.position; };
    for (const o of kit.group.children) if (!o.isInstancedMesh && Math.hypot(mid(o).x - x, mid(o).z - z) < r) { const c = o.clone(); c.position.x -= x; c.position.z -= z; c.position.y -= base; root.add(c); }
    return { root };
  },
});
const whole = (world, group, id, name, size) => ({ id, name, group, size, y: 0, wide: true, async make(set) { const { kit } = await table(world, set); return { root: kit.group }; } });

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
    ['banana', 'Banana', [60, 40], 2, 23, 1.6], ['orange', 'Orange', [40, -22], 2, 8.6, 3.6], ['apple', 'Apple', [-40, -6], 2, 9.6, 4]].map((a) => thing('breakfast', 'Breakfast table', ...a)),
  whole('breakfast', 'Breakfast table', 'breakfast', 'Whole table', 230),
];
