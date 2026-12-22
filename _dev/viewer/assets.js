// What the viewer shows. make(set, colour) resolves to { root, extra?, size, y } for set 'old' or 'new':
// size: about how wide it is in table units (sets the zoom), y: height to look at.
import { buildCar, syncCar, loadCarModel, disposeCar } from '../../js/cars.js';
import { PLAYER_COLORS } from '../../js/util.js';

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
];
