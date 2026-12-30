// Vehicle showroom: photographs one vehicle, old (built in code) or new (from Blender), with the light, tone mapping
// and environment of the game. Driven by compare.py through window.shoot().
import * as THREE from '../../vendor/three.bundle.js';
import { RoomEnvironment } from '../../vendor/three.bundle.js';
import { buildCar, syncCar, loadCarModel, disposeCar } from '../../js/cars.js';
import { PLAYER_COLORS } from '../../js/util.js';

const canvas = document.querySelector('#c');
const r = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap;
r.toneMapping = THREE.ACESFilmicToneMapping; r.info.autoReset = false;
const scene = new THREE.Scene(); scene.background = new THREE.Color(0xcfc6b8);
const pm = new THREE.PMREMGenerator(r); scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.55;
scene.add(new THREE.HemisphereLight(0xfff6e8, 0x6b5a48, 0.6));
const sun = new THREE.DirectionalLight(0xfff1dc, 2.4); sun.position.set(-18, 40, -14); sun.castShadow = true;
sun.shadow.mapSize.set(4096, 4096); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02; sun.shadow.radius = 3;
Object.assign(sun.shadow.camera, { left: -9, right: 9, top: 9, bottom: -9, near: 1, far: 100 }); scene.add(sun);
const floor = new THREE.Mesh(new THREE.PlaneGeometry(400, 400), new THREE.MeshStandardMaterial({ color: 0xcfc6b8, roughness: 0.9 }));
floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
const cam = new THREE.PerspectiveCamera(24, 1, 0.5, 300);
const VIEWS = { // azimuth from the nose, elevation, distance, height looked at
  front: [0.62, 0.36, 14.5, 0.75], rear: [Math.PI - 0.62, 0.42, 14.5, 0.75], side: [Math.PI / 2, 0.08, 14.5, 0.8],
  top: [Math.PI / 2, 1.5, 14.5, 0.5], game: [Math.PI / 2 + 0.5, 1.08, 34, 0.5], close: [0.75, 0.22, 9, 0.7],
};
let cur = null;
window.shoot = async ({ type, set = 'old', color = 0, view = 'front', w = 900, h = 600, dist = 1, steer = 0.45 }) => {
  if (cur) { scene.remove(cur.root, cur.shadow); disposeCar(cur); }
  if (set === 'new') await loadCarModel(type);
  const m = (cur = buildCar(type, PLAYER_COLORS[color], color + 1, set === 'old'));
  scene.add(m.root, m.shadow);
  const boat = type === 'boat';
  syncCar(m, { x: 0, y: boat ? 0.42 : 0, z: 0, angle: 0, w: 0, fwdSpeed: 0, speed: 0, airborne: false, vy: 0, groundSlope: 0, lastRamp: null, state: 'show', index: 0, throttle: 0, stun: 0, wheelSpin: 0.35, steerVis: steer, groundY: 0, spec: {} }, 0);
  r.setPixelRatio(1); r.setSize(w, h); cam.aspect = w / h; cam.updateProjectionMatrix();
  const [az, el, d0, ty] = VIEWS[view], d = d0 * dist, up = type === 'monster' ? 0.7 : type === 'truck' || type === 'rover' ? 0.35 : 0;
  cam.position.set(Math.cos(az) * Math.cos(el) * d, ty + up + Math.sin(el) * d, Math.sin(az) * Math.cos(el) * d); cam.lookAt(0, ty + up, 0);
  await document.fonts.ready;
  r.info.reset(); r.render(scene, cam);
  const all = { calls: r.info.render.calls, tris: r.info.render.triangles };
  let tris = 0, meshes = 0; m.root.traverse((o) => { if (o.isMesh) { meshes++; tris += (o.geometry.index ? o.geometry.index.count : o.geometry.attributes.position.count) / 3; } });
  const box = new THREE.Box3().setFromObject(m.root);
  return { type, set, meshes, tris: Math.round(tris), frame: all, box: [...box.min.toArray(), ...box.max.toArray()].map((v) => +v.toFixed(2)) };
};
window.ready = true;
