// Old and new versions of the game's models next to each other or under a slider, in the game's light.
import * as THREE from '../../vendor/three.bundle.js';
import { RoomEnvironment } from '../../vendor/three.bundle.js';
import { PLAYER_COLORS } from '../../js/util.js';
import { setMaxAnisotropy } from '../../js/textures.js';
import { ASSETS, world } from './assets.js';

const $ = (s) => document.querySelector(s), canvas = $('#c');
const r = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.toneMapping = THREE.ACESFilmicToneMapping; r.info.autoReset = false;
setMaxAnisotropy(Math.min(8, r.capabilities.getMaxAnisotropy()));
const scene = new THREE.Scene(); scene.background = new THREE.Color(0xcfc6b8); const FOG = (scene.fog = new THREE.Fog(0xcfc6b8, 200, 900));
const pm = new THREE.PMREMGenerator(r); scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture; scene.environmentIntensity = 0.55;
const hemi = new THREE.HemisphereLight(0xfff6e8, 0x6b5a48, 0.6); scene.add(hemi);
const sun = new THREE.DirectionalLight(0xfff1dc, 2.4); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02; sun.shadow.radius = 3; scene.add(sun, sun.target);
const floor = new THREE.Mesh(new THREE.CircleGeometry(2000, 48), new THREE.MeshStandardMaterial({ color: 0xcfc6b8, roughness: 0.9 })); floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true; scene.add(floor);
const cam = new THREE.PerspectiveCamera(24, 1, 0.5, 2500);

const S = { asset: null, mode: 'side', color: 0, az: 0.62, el: 0.36, zoom: 1, cut: 0.5, race: false, spin: true };
const show = { old: null, new: null };
let dirty = true, turn = 0;

const vis = (o, on) => { if (o) { o.root.visible = on; if (o.extra) o.extra.visible = on; } };
const drop = (o) => { if (o) { scene.remove(o.root); if (o.extra) scene.remove(o.extra); o.dispose?.(); } };
const count = (root) => { let n = 0; root.traverse((o) => { if (o.isMesh) n += (o.geometry.index ? o.geometry.index.count : o.geometry.attributes.position?.count ?? 0) / 3 * (o.isInstancedMesh ? o.count : 1); }); return Math.round(n); };

const short = (n) => (n < 1000 ? n : `${(n / 1000).toFixed(1)}k`);

// Daylight for single objects and the breakfast table; other tables bring their own light (OWN).
const DAY = { sunColor: 0xfff1dc, sunIntensity: 2.4, hemiSky: 0xfff6e8, hemiGround: 0x6b5a48, hemiIntensity: 0.6, envIntensity: 0.55, exposure: 1, background: 0xcfc6b8, sunDir: [-0.45, 1, -0.35] };
function light(cfg) {
  const L = { ...DAY, ...cfg }; sun.color.set(L.sunColor); sun.intensity = L.sunIntensity; hemi.color.set(L.hemiSky); hemi.groundColor.set(L.hemiGround); hemi.intensity = L.hemiIntensity;
  scene.environmentIntensity = L.envIntensity; r.toneMappingExposure = L.exposure; scene.background.set(L.background); return new THREE.Vector3(...L.sunDir);
}
const NIGHT = new Set(['rooftop', 'gingerbread', 'toybox', 'bowling', 'fouer', 'tomb', 'pinball', 'chemlab', 'dollhouse', 'watchmaker', 'desk', 'pool', 'sushi', 'vinyl', 'stage', 'robot']), OWN = new Set(['rooftop', 'garden', 'gingerbread', 'toybox', 'butter', 'pass', 'bowling', 'moselle', 'fouer', 'grund', 'oldtown', 'giza', 'nile', 'tomb', 'valley', 'workshop', 'boardroom', 'mars', 'railway', 'pinball', 'chemlab', 'dollhouse', 'watchmaker', 'desk', 'bathroom', 'pool', 'watertable', 'sushi', 'vinyl', 'stage', 'volcano', 'dino', 'castle', 'pirate', 'robot', 'longgrass', 'fridge', 'duck', 'cheese']); // OWN: shown in the table's own light

// The two rows of buttons scroll sideways: by finger, by mouse wheel, and by themselves to the chosen button.
const ROWS = [$('#groups'), $('#assets')];
const edges = (row) => { const end = row.scrollWidth - row.clientWidth; row.style.setProperty('--l', row.scrollLeft > 2 ? '36px' : '0px'); row.style.setProperty('--r', row.scrollLeft < end - 2 ? '36px' : '0px'); };
const reveal = (row) => { const b = row.querySelector('[aria-pressed="true"]'); if (b) { const c = b.getBoundingClientRect(), f = row.getBoundingClientRect(); row.scrollLeft += c.left + c.width / 2 - f.left - f.width / 2; } };
for (const row of ROWS) {
  row.addEventListener('scroll', () => edges(row), { passive: true });
  row.addEventListener('wheel', (e) => { if (Math.abs(e.deltaY) > Math.abs(e.deltaX)) { e.preventDefault(); row.scrollLeft += e.deltaY; } }, { passive: false });
}
addEventListener('resize', () => ROWS.forEach((row) => { reveal(row); edges(row); }));

async function load(asset, keep = false) {
  const my = ++turn; $('#busy').hidden = false; $('#busy').textContent = 'Loading…';
  try {
    const [a, b] = [await asset.make('old', S.color), await asset.make('new', S.color)];
    if (my !== turn) { drop(a); drop(b); return; }
    drop(show.old); drop(show.new); show.old = a; show.new = b;
    for (const o of [a, b]) { scene.add(o.root); if (o.extra) scene.add(o.extra); }
    const dir = light(OWN.has(asset.world) ? (await world(asset.world)).lighting : null), at = b.at || [0, 0];
    S.asset = asset; scene.fog = asset.wide ? null : FOG; document.body.classList.toggle('night', NIGHT.has(asset.world));
    if (!keep) { S.zoom = 1; if (!S.race) S.el = asset.el ?? (asset.spot ? 0.75 : asset.wide ? 0.9 : asset.colors ? 0.36 : 0.5); if (asset.az != null) S.az = asset.az; }
    const d = asset.size * 1.7; Object.assign(sun.shadow.camera, { left: -d, right: d, top: d, bottom: -d, near: 1, far: 40 + d * 6 }); sun.shadow.camera.far = 60 + d * 10; sun.shadow.camera.updateProjectionMatrix(); floor.visible = !asset.wide; sun.target.position.set(at[0], 0, at[1]); sun.position.copy(dir).multiplyScalar(40 * (0.5 + d / 14)).add(sun.target.position);
    for (const [set, o] of [['old', a], ['new', b]]) $(`#tag-${set} small`).textContent = asset.spot ? '' : `${short(count(o.root))} triangles`; // a spot shows part of a table
    $('#busy').hidden = true; history.replaceState(null, '', '#' + asset.id); ui();
  } catch (e) { console.error(e); if (my === turn) $('#busy').textContent = `Could not load this one: ${e.message}`; }
  dirty = true;
}

// ---------- drawing ----------
function layout() {
  const w = innerWidth, h = innerHeight, top = $('header').getBoundingClientRect().bottom, bottom = $('footer').getBoundingClientRect().top;
  if (S.mode === 'slide') return { w, h, top, bottom, parts: [['old', 0, 0, w, h, 0, S.cut * w], ['new', 0, 0, w, h, S.cut * w, w]] };
  if (w >= h) return { w, h, top, bottom, parts: [['old', 0, 0, w / 2, h], ['new', w / 2, 0, w / 2, h]] };
  const m = (top + bottom) / 2; return { w, h, top, bottom, tall: true, parts: [['old', 0, 0, w, m], ['new', 0, m, w, h - m]] };
}
function draw() {
  const L = layout(), { w, h } = L, a = S.asset; if (!a || !show.old) return;
  const pr = Math.min(devicePixelRatio || 1, 2); if (r.getPixelRatio() !== pr || canvas.width !== Math.floor(w * pr) || canvas.height !== Math.floor(h * pr)) { r.setPixelRatio(pr); r.setSize(w, h, false); }
  r.info.reset(); r.setScissorTest(true);
  for (const [set, x, y, pw, ph, c0 = x, c1 = x + pw] of L.parts) {
    vis(show.old, set === 'old'); vis(show.new, set === 'new');
    if (c1 - c0 < 1) continue;
    // the part of this pane that no buttons cover
    const y0 = Math.max(y, L.top), y1 = Math.min(y + ph, L.bottom), fh = Math.max(60, y1 - y0), t = Math.tan(cam.fov * Math.PI / 360);
    let d;
    if (S.race) d = (ph * 92 / Math.max(w, h)) / 2 / t; // as large as in a race on this screen
    else d = Math.max(a.size * 0.62 / (t * pw / ph), a.size * 0.5 / (t * fh / ph)) * S.zoom * 1.12;
    const el = S.race ? 1.08 : S.el, ty = a.y || 0, [ax, az] = (set === 'old' ? show.old : show.new).at || [0, 0];
    cam.aspect = pw / ph; cam.near = Math.max(0.2, d * 0.05); cam.far = Math.max(2500, d * 4); cam.position.set(ax + Math.cos(S.az) * Math.cos(el) * d, ty + Math.sin(el) * d, az + Math.sin(S.az) * Math.cos(el) * d); cam.lookAt(ax, ty, az);
    cam.setViewOffset(pw, ph, 0, -((y0 + y1) / 2 - (y + ph / 2)), pw, ph);
    r.setViewport(x, h - y - ph, pw, ph); r.setScissor(c0, h - y - ph, c1 - c0, ph); r.render(scene, cam);
  }
  const line = $('#line'), slide = S.mode === 'slide'; line.hidden = false; line.classList.toggle('still', !slide);
  if (L.tall) Object.assign(line.style, { left: '0', width: '100%', marginLeft: 0, top: `${L.parts[1][2] - 1}px`, bottom: 'auto', height: '3px' });
  else Object.assign(line.style, { left: `${slide ? S.cut * w : w / 2}px`, width: '', marginLeft: '', top: '0', bottom: '0', height: '' });
  const to = $('#tag-old').style, tn = $('#tag-new').style;
  to.left = '12px'; to.top = `${L.top + 2}px`;
  if (L.tall) { tn.left = '12px'; tn.right = 'auto'; tn.top = `${L.parts[1][2] + 10}px`; } else if (slide) { tn.left = 'auto'; tn.right = '12px'; tn.top = to.top; } else { tn.left = `${w / 2 + 12}px`; tn.right = 'auto'; tn.top = to.top; }
}
let last = 0;
function frame(t) { if (S.spin && !S.race && S.asset && S.asset.az == null) { S.az += Math.min(50, t - last) * 0.00025; dirty = true; } last = t; if (dirty) { dirty = false; draw(); } requestAnimationFrame(frame); }

// ---------- buttons ----------
const press = (b, on) => b.setAttribute('aria-pressed', on);
const button = (text, on, fn) => { const b = document.createElement('button'); b.textContent = text; press(b, on); b.onclick = fn; return b; };
function ui() {
  const a = S.asset; $('#name').textContent = a.name;
  for (const b of document.querySelectorAll('[data-mode]')) press(b, b.dataset.mode === S.mode); press($('#race'), S.race);
  const groups = [...new Set(ASSETS.map((q) => q.group))];
  $('#groups').hidden = groups.length < 2; $('#groups').replaceChildren(...groups.map((g) => button(g, g === a.group, () => load(ASSETS.find((q) => q.group === g)))));
  const at = $('#assets').scrollLeft; $('#assets').replaceChildren(...ASSETS.filter((q) => q.group === a.group).map((q) => button(q.name, q === a, () => load(q)))); $('#assets').scrollLeft = at;
  for (const row of ROWS) { reveal(row); edges(row); }
  $('#colors').hidden = !a.colors;
  $('#colors').replaceChildren(...(a.colors ? PLAYER_COLORS.slice(0, 4) : []).map((c, i) => { const b = button('', i === S.color, () => { S.color = i; load(a, true); }); b.style.backgroundColor = c.hex; b.setAttribute('aria-label', c.name); return b; }));
  dirty = true;
}
for (const b of document.querySelectorAll('[data-mode]')) b.onclick = () => { S.mode = b.dataset.mode; ui(); };
$('#race').onclick = () => { S.race = !S.race; ui(); };

// ---------- turning and zooming ----------
const P = new Map(); let gap = 0;
const zoom = (k) => { S.race = false; S.zoom = Math.min(4, Math.max(0.3, S.zoom * k)); press($('#race'), false); dirty = true; };
canvas.onpointerdown = (e) => { canvas.setPointerCapture(e.pointerId); P.set(e.pointerId, [e.clientX, e.clientY]); S.spin = false; gap = 0; };
canvas.onpointermove = (e) => {
  const p = P.get(e.pointerId); if (!p) return;
  if (P.size === 1) { S.az += (e.clientX - p[0]) * 0.008; if (!S.race) S.el = Math.min(1.5, Math.max(0.06, S.el + (e.clientY - p[1]) * 0.006)); }
  p[0] = e.clientX; p[1] = e.clientY;
  if (P.size === 2) { const [a, b] = [...P.values()], g = Math.hypot(a[0] - b[0], a[1] - b[1]); if (gap) zoom(gap / g); gap = g; }
  dirty = true;
};
canvas.onpointerup = canvas.onpointercancel = (e) => { P.delete(e.pointerId); gap = 0; };
canvas.addEventListener('wheel', (e) => { e.preventDefault(); S.spin = false; zoom(Math.exp(e.deltaY * 0.001)); }, { passive: false });
const line = $('#line');
line.onpointerdown = (e) => { line.setPointerCapture(e.pointerId); };
line.onpointermove = (e) => { if (line.hasPointerCapture(e.pointerId)) { S.cut = Math.min(0.98, Math.max(0.02, e.clientX / innerWidth)); dirty = true; } };
addEventListener('resize', () => { dirty = true; });
addEventListener('keydown', (e) => {
  const i = ASSETS.indexOf(S.asset);
  if (e.key === 'ArrowRight') load(ASSETS[(i + 1) % ASSETS.length]); else if (e.key === 'ArrowLeft') load(ASSETS[(i + ASSETS.length - 1) % ASSETS.length]);
});

window.__viewer = { S, ASSETS, load, redraw: () => { dirty = true; } };
await document.fonts.ready;
load(ASSETS.find((q) => '#' + q.id === location.hash) || ASSETS[0]);
requestAnimationFrame(frame);
