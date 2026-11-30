/*
================================================================================
 graphs.js  --  AI MODELS IN 4-D: the drawing engine
================================================================================

 WHAT THIS FILE DOES
 Reads data/latest.json (written by tools/fetch_artificial_analysis.py) and
 draws it as a four-dimensional scatter graph, on a flat screen and in a VR
 headset, from the SAME scene (one world, two bodies - the AI Panorama rule).

 THE IDEA
 Every model is one ball at four coordinates:
   x = cost per task, y = intelligence, z = time per task, w = this page's
   4th measurement.
 The 4th coordinate is a REAL DIRECTION in space, drawn the way a tesseract
 is drawn: the 4-D perspective of lib/fourd.js (AI Panorama's maths, copied
 unchanged) puts the worst end of w on the small INNER cube and the best end
 on the big OUTER cube. A ball travels outward as it gets better on w.

 ONE DIRECTION RULE FOR EVERY AXIS: the good end is +1. Right, up, near and
 outward always mean better, whatever the measurement. So the GREEN BOX sits
 in the corner (+1,+1,+1,+1) and the RED BOX in (-1,-1,-1,-1). By default each
 box reaches halfway along every axis (Nir's 2-D "smart and cheap quadrant",
 in 4-D); the reader can drag every wall in the "Box limits" panel.

 THE TWO 4-D ACTS (Nir chose both, 2026-11-30):
   SWIM - a slab moves along the 4th direction; balls inside it are solid,
          the rest fog (never invisible: AI Panorama's fog floor).
   TURN - a 90 degree rotation in the XW / YW / ZW plane swaps the 4th
          measurement into left-right, up-down or near-far.
 Turning the BOX in ordinary 3-D (drag, right stick) is a separate thing: it
 rotates the group, never the 4x4 matrix Q. Q stays a clean "which
 measurement points where" table, so the side panel can say it in words.

 THIS FILE KNOWS NOTHING ABOUT ANY PARTICULAR MODEL OR MEASUREMENT. Pages,
 labels, units and directions all come from the data file.
================================================================================
*/

import * as THREE from './vendor/three.module.min.js';
import { View4D, slabVisibility } from './lib/fourd.js';

const data = await (await fetch('data/latest.json', { cache: 'no-cache' })).json();
const models = data.models;
const N = models.length;
const METRICS = data.metrics;
const BASE = [data.base_axes.x, data.base_axes.y, data.base_axes.z];

// ---- Words and constants ---------------------------------------------------------

const AXIS_WORDS = ['left-right', 'up-down', 'near-far', '4th: in-out'];
const PLUS_WORDS = ['right', 'up', 'near', 'outward'];
const MINUS_WORDS = ['left', 'down', 'far', 'inward'];
const SNAP_MS = 750;
const GLIDE_MS = 650;
const TURN_DEGREES_PER_SECOND = 25;     // comfort cap, same as AI Panorama
const SWIM_PER_SECOND = 0.5;            // same as AI Panorama
const SLAB = 0.5;                       // slab thickness, in units of the -1..+1 axis
const TIP = 1.16;                       // axis tips stand a little past the box
const EYE = 3;                          // 4-D eye distance: outer cube = 2 x inner cube
const IDENTITY = () => new Float64Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]);

// ---- Numbers -------------------------------------------------------------------

function numeric(key, value) {
  if (value === null || value === undefined) return null;
  const m = METRICS[key];
  if (m.scale === 'date') return Date.parse(value) / 86400000;
  if (m.scale === 'log') return Math.log10(value);
  return value;
}

function fromNumeric(key, n) {
  const m = METRICS[key];
  if (m.scale === 'date') return new Date(n * 86400000).toISOString().slice(0, 10);
  if (m.scale === 'log') return Math.pow(10, n);
  return n;
}

function formatValue(key, v) {
  if (v === null || v === undefined) return 'no data';
  const f = METRICS[key].format;
  if (f === 'date') {
    const d = new Date(v + 'T00:00:00Z');
    return d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' });
  }
  if (f === 'tokens') {
    if (v >= 1e6) return (v / 1e6).toFixed(2).replace(/\.?0+$/, '') + 'M tokens';
    if (v >= 1e3) return Math.round(v / 1e3) + 'k tokens';
    return Math.round(v) + ' tokens';
  }
  if (f === '$0.00') return '$' + (v >= 100 ? v.toFixed(0) : v.toFixed(2));
  if (f === '0.0 min') return v.toFixed(1) + ' min';
  if (f === '0.0 s') return v.toFixed(1) + ' s';
  if (f === '0 tok/s') return Math.round(v) + ' tok/s';
  if (f === '0%') return Math.round(v) + '%';
  return v.toFixed(1);
}

// The range of every measurement over the models shown (all pages show the
// same models, so one range per measurement, computed once).
const RANGES = {};
for (const key of Object.keys(METRICS)) {
  const values = models.map((m) => numeric(key, m.values[key])).filter((x) => x !== null);
  let lo = Math.min(...values), hi = Math.max(...values);
  if (hi - lo < 1e-9) { lo -= 1; hi += 1; }
  const pad = (hi - lo) * 0.06;
  RANGES[key] = { lo: lo - pad, hi: hi + pad };
}

/** One measurement as a coordinate from -1 (worst) to +1 (best). */
function coordinate(key, value) {
  const n = numeric(key, value);
  if (n === null) return null;
  const r = RANGES[key];
  let t = ((n - r.lo) / (r.hi - r.lo)) * 2 - 1;
  if (METRICS[key].better === 'lower') t = -t;
  return t;
}

/** The real value that sits at coordinate t (the inverse of coordinate). */
function valueAt(key, t) {
  if (METRICS[key].better === 'lower') t = -t;
  const r = RANGES[key];
  return fromNumeric(key, r.lo + ((t + 1) / 2) * (r.hi - r.lo));
}

function worstAndBest(key) {
  const ranked = models.map((m) => m.values[key]).filter((v) => v !== null && v !== undefined)
    .sort((a, b) => coordinate(key, a) - coordinate(key, b));
  return [ranked[0], ranked[ranked.length - 1]];
}

// ---- The scene --------------------------------------------------------------------

const canvas = document.getElementById('view');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.setSize(window.innerWidth, window.innerHeight);
renderer.xr.enabled = true;
renderer.xr.setFramerate?.(72);

const scene = new THREE.Scene();
scene.background = new THREE.Color(0xe8ebf0);
scene.add(new THREE.HemisphereLight(0xffffff, 0x9aa2ad, 2.2));
const sun = new THREE.DirectionalLight(0xffffff, 1.6);
sun.position.set(2, 4, 3);
scene.add(sun);

const camera = new THREE.PerspectiveCamera(40, window.innerWidth / window.innerHeight, 0.05, 100);
const SCREEN_CAMERA = new THREE.Vector3(0, 0.2, 12.4);
const SCREEN_LOOK = new THREE.Vector3(0, -0.55, 0);
camera.position.copy(SCREEN_CAMERA);
camera.lookAt(SCREEN_LOOK);

const graph = new THREE.Group();
graph.rotation.order = 'YXZ';
const HOME_TURN = { x: 0.22, y: -0.5 };
graph.rotation.set(HOME_TURN.x, HOME_TURN.y, 0);
scene.add(graph);

const view = new View4D({ eyeDistance: EYE });

// ---- Text labels drawn on canvases -------------------------------------------------

function makeLabel(text, { height = 0.15, bold = false, ink = '#1d2229', background = 'rgba(255,255,255,0.82)' } = {}) {
  const c = document.createElement('canvas');
  const ctx = c.getContext('2d');
  const font = `${bold ? 700 : 500} 44px system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`;
  ctx.font = font;
  const padding = 14;
  const width = Math.ceil(ctx.measureText(text).width) + padding * 2;
  c.width = width; c.height = 64;
  ctx.font = font;
  if (background) { ctx.fillStyle = background; ctx.beginPath(); ctx.roundRect(0, 4, width, 56, 14); ctx.fill(); }
  ctx.fillStyle = ink;
  ctx.textBaseline = 'middle';
  ctx.fillText(text, padding, 33);
  const texture = new THREE.CanvasTexture(c);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.anisotropy = 4;
  const sprite = new THREE.Sprite(new THREE.SpriteMaterial({ map: texture, depthWrite: false, transparent: true }));
  sprite.scale.set(height * (width / 64), height, 1);
  sprite.renderOrder = 3;
  return sprite;
}

function dispose(sprite) {
  if (!sprite) return;
  sprite.parent?.remove(sprite);
  sprite.material.map.dispose();
  sprite.material.dispose();
}

// ---- The balls, their names and their stems -------------------------------------------

const ballGeometry = new THREE.SphereGeometry(1, 32, 20);
const balls = models.map((m, i) => {
  const material = new THREE.MeshStandardMaterial({ color: new THREE.Color(m.colour), roughness: 0.42, metalness: 0.05, transparent: true });
  const mesh = new THREE.Mesh(ballGeometry, material);
  mesh.userData.index = i;
  mesh.renderOrder = 2;
  graph.add(mesh);
  const label = makeLabel(m.name, { height: 0.15 });
  graph.add(label);
  return { mesh, material, label };
});

const stemPositions = new Float32Array(N * 6);
const stemGeometry = new THREE.BufferGeometry();
stemGeometry.setAttribute('position', new THREE.BufferAttribute(stemPositions, 3));
graph.add(new THREE.LineSegments(stemGeometry, new THREE.LineBasicMaterial({ color: 0x8a939e, transparent: true, opacity: 0.6 })));

// ---- Hyper-boxes: corners, edges and square faces of a 4-D (or 3-D) box ----------------

/** Corner k of a box: bit a of k chooses the low (0) or high (1) end of axis a. */
function boxCorner(k, low, high, hasW) {
  return [0, 1, 2, 3].map((a) => (a === 3 && !hasW ? 0 : (k >> a) & 1 ? high[a] : low[a]));
}

/** Edges (corner pairs) and square faces (corner quads) of a box with `dims` axes. */
function boxTopology(dims) {
  const count = 1 << dims, edges = [], faces = [];
  for (let k = 0; k < count; k++) for (let a = 0; a < dims; a++) { const j = k ^ (1 << a); if (k < j) edges.push([k, j]); }
  for (let a = 0; a < dims; a++) for (let b = a + 1; b < dims; b++) {
    const others = [...Array(dims).keys()].filter((x) => x !== a && x !== b);
    for (let f = 0; f < 1 << others.length; f++) {
      let base = 0;
      others.forEach((o, n) => { if ((f >> n) & 1) base |= 1 << o; });
      faces.push([base, base | (1 << a), base | (1 << a) | (1 << b), base | (1 << b)]);
    }
  }
  return { count, edges, faces };
}
const TOPO = { 3: boxTopology(3), 4: boxTopology(4) };

/** One drawable box: see-through faces plus a crisp outline, updated every frame. */
function makeBoxMesh(faceColour, edgeColour, faceOpacity, edgeOpacity) {
  const maxFaces = TOPO[4].faces.length, maxEdges = TOPO[4].edges.length;
  const facePositions = new Float32Array(maxFaces * 4 * 3);
  const index = [];
  for (let f = 0; f < maxFaces; f++) index.push(f * 4, f * 4 + 1, f * 4 + 2, f * 4, f * 4 + 2, f * 4 + 3);
  const faceGeometry = new THREE.BufferGeometry();
  faceGeometry.setAttribute('position', new THREE.BufferAttribute(facePositions, 3));
  faceGeometry.setIndex(index);
  const faces = new THREE.Mesh(faceGeometry, new THREE.MeshBasicMaterial({
    color: faceColour, transparent: true, opacity: faceOpacity, side: THREE.DoubleSide, depthWrite: false }));
  faces.renderOrder = 1;
  const edgePositions = new Float32Array(maxEdges * 6);
  const edgeGeometry = new THREE.BufferGeometry();
  edgeGeometry.setAttribute('position', new THREE.BufferAttribute(edgePositions, 3));
  const edges = new THREE.LineSegments(edgeGeometry, new THREE.LineBasicMaterial({ color: edgeColour, transparent: true, opacity: edgeOpacity }));
  graph.add(faces); graph.add(edges);
  return { faces, edges, facePositions, edgePositions, faceGeometry, edgeGeometry, faceOpacity };
}

/** Copy the projected corners (starting at point index p0 in out3) into a box's geometry. */
function drawBox(box, p0, dims) {
  const topo = TOPO[dims];
  const at = (k, out, o) => { const s = (p0 + k) * 3; out[o] = out3[s]; out[o + 1] = out3[s + 1]; out[o + 2] = out3[s + 2]; };
  topo.faces.forEach((quad, f) => quad.forEach((k, n) => at(k, box.facePositions, (f * 4 + n) * 3)));
  topo.edges.forEach(([a, b], e) => { at(a, box.edgePositions, e * 6); at(b, box.edgePositions, e * 6 + 3); });
  box.faceGeometry.setDrawRange(0, topo.faces.length * 6);
  box.edgeGeometry.setDrawRange(0, topo.edges.length * 2);
  box.faceGeometry.attributes.position.needsUpdate = true;
  box.edgeGeometry.attributes.position.needsUpdate = true;
  // 24 overlapping faces in 4-D would add up to a fog; thinner when there are more.
  box.faces.material.opacity = dims === 4 ? box.faceOpacity * 0.55 : box.faceOpacity;
}

const frame = makeBoxMesh(0xffffff, 0xa4adb8, 0, 1);         // the grey tesseract frame
const greenBox = makeBoxMesh(0x51cf66, 0x2b8a3e, 0.16, 0.9);
const redBox = makeBoxMesh(0xff6b6b, 0xc92a2a, 0.16, 0.9);
frame.faces.visible = false;

const axisPositions = new Float32Array(4 * 6);
const axisGeometry = new THREE.BufferGeometry();
axisGeometry.setAttribute('position', new THREE.BufferAttribute(axisPositions, 3));
graph.add(new THREE.LineSegments(axisGeometry, new THREE.LineBasicMaterial({ color: 0x39414c })));
let axisLabels = [null, null, null, null];
const greenLabel = makeLabel('\u2714 GREEN BOX: the best corner', { height: 0.17, bold: true, ink: '#1f6f30', background: 'rgba(225,247,229,0.92)' });
const redLabel = makeLabel('\u2718 RED BOX: the worst corner, avoid', { height: 0.17, bold: true, ink: '#a61e1e', background: 'rgba(253,230,230,0.92)' });
graph.add(greenLabel); graph.add(redLabel);

// The swim slab, drawn as the cube where the slab cuts the 4th direction.
const slabBox = makeBoxMesh(0x4dabf7, 0x1c7ed6, 0.05, 0.8);

// ---- All 4-D points, projected in ONE pass per frame (AI Panorama's rule) ----------------
//   models | frame (16) | green box (16) | red box (16) | slab (16) | origin + 4 tips
const P_MODELS = 0, P_FRAME = N, P_GREEN = N + 16, P_RED = N + 32, P_SLAB = N + 48, P_ORIGIN = N + 64, P_TIPS = N + 65;
const COUNT = N + 69;
const points4 = new Float32Array(COUNT * 4);
const out3 = new Float32Array(COUNT * 3);
const outW = new Float32Array(COUNT);
const outScale = new Float32Array(COUNT);

// ---- Box limits: one wall per measurement per box, kept per measurement --------------------

// limits[key] = { green: t, red: t } in -1..+1 coordinates. Default: halfway.
const limits = {};
for (const key of Object.keys(METRICS)) limits[key] = { green: 0, red: 0 };

function insideGreen(i) { return pageKeys.filter(Boolean).every((k) => coordinate(k, models[i].values[k]) >= limits[k].green); }
function insideRed(i) { return pageKeys.filter(Boolean).every((k) => coordinate(k, models[i].values[k]) <= limits[k].red); }

function writeBoxCorners() {
  const hasW = pageKeys[3] !== null;
  const gLow = [0, 1, 2, 3].map((a) => (pageKeys[a] ? limits[pageKeys[a]].green : 0));
  const rHigh = [0, 1, 2, 3].map((a) => (pageKeys[a] ? limits[pageKeys[a]].red : 0));
  for (let k = 0; k < 16; k++) {
    points4.set(boxCorner(k, [-1, -1, -1, -1], [1, 1, 1, 1], hasW), (P_FRAME + k) * 4);
    points4.set(boxCorner(k, gLow, [1, 1, 1, 1], hasW), (P_GREEN + k) * 4);
    points4.set(boxCorner(k, [-1, -1, -1, -1], rHigh, hasW), (P_RED + k) * 4);
  }
  boxesDirty = true;
}
let boxesDirty = true;

// ---- Pages ------------------------------------------------------------------------

const pages = data.pages;
let pageIndex = 0;
let pageKeys = [];
let glide = null;
const modelTarget = new Float32Array(N * 4);
const modelShown = new Float32Array(N * 4);
let firstPage = true;

function setPage(index) {
  pageIndex = (index + pages.length) % pages.length;
  const page = pages[pageIndex];
  pageKeys = [...BASE, page.w];
  const hasW = page.w !== null;

  for (let i = 0; i < N; i++) {
    for (let a = 0; a < 4; a++) {
      const key = pageKeys[a];
      const c = key ? coordinate(key, models[i].values[key]) : 0;
      modelTarget[i * 4 + a] = c === null ? 0 : c;
    }
  }
  const originW = hasW ? -1 : 0;
  points4.set([-1, -1, -1, originW], P_ORIGIN * 4);
  for (let a = 0; a < 4; a++) {
    const tip = [-1, -1, -1, originW];
    tip[a] = a === 3 && !hasW ? 0 : TIP;
    points4.set(tip, (P_TIPS + a) * 4);
  }
  if (!hasW) { view.Q = IDENTITY(); snap = null; swim.on = false; }
  writeBoxCorners();

  axisLabels.forEach(dispose);
  axisLabels = pageKeys.map((key, a) => {
    if (!key) return null;
    const [worst, best] = worstAndBest(key);
    const label = makeLabel(`${METRICS[key].label}  ${formatValue(key, worst)} \u2192 ${formatValue(key, best)} (${METRICS[key].short})`,
      { height: 0.2, bold: true, background: 'rgba(255,255,255,0.9)' });
    graph.add(label);
    return label;
  });

  if (firstPage) { modelShown.set(modelTarget); firstPage = false; glide = null; }
  else glide = { from: Float32Array.from(modelShown), t: 0 };

  document.getElementById('page-title').textContent = `${pageIndex + 1}. ${page.title}`;
  document.getElementById('page-count').textContent = `${pageIndex + 1} / ${pages.length}`;
  document.getElementById('look-for').textContent = page.look_for;
  ['swap-x', 'swap-y', 'swap-z', 'swim-on', 'swim'].forEach((id) => { document.getElementById(id).disabled = !hasW; });
  if (location.hash !== `#page-${pageIndex + 1}`) history.replaceState(null, '', `#page-${pageIndex + 1}`);
  buildLimitsPanel();
  updateSwimUi();
  requestAnimationFrame(layout);
  nowSignature = '';
  vrPanelDirty = true;
  if (pinned !== -1) showCard(pinned, lastCardX, lastCardY, true);
}

// ---- TURN: through the 4th dimension ---------------------------------------------

let snap = null;

/** Which data measurement each view direction shows now, and whether it is reversed. */
function currentMapping() {
  const Q = view.Q, rows = [];
  for (let out = 0; out < 4; out++) {
    let best = 0, bestAbs = -1;
    for (let j = 0; j < 4; j++) { const q = Q[j * 4 + out]; if (Math.abs(q) > bestAbs) { bestAbs = Math.abs(q); best = j; } }
    rows.push({ data: best, sign: Math.sign(Q[best * 4 + out]) || 1, clean: bestAbs > 0.9 });
  }
  return rows;
}

function swapIntoView(axis) {
  if (snap || pages[pageIndex].w === null) return;
  const fourthNow = currentMapping()[3];
  // -sign*90 degrees in the (axis, w) plane brings whatever is in the 4th
  // direction now into this direction with its good end positive, and sends
  // what was there into the 4th direction. The same button turns it back.
  snap = { plane: ['xw', 'yw', 'zw'][axis], theta: -fourthNow.sign * Math.PI / 2, done: 0 };
}

function easeInOut(t) { return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }

function advanceSnap(deltaMs) {
  if (!snap) return;
  const before = easeInOut(Math.min(snap.done / SNAP_MS, 1));
  snap.done += deltaMs;
  const after = easeInOut(Math.min(snap.done / SNAP_MS, 1));
  view.rotate(snap.plane, snap.theta * (after - before));
  if (snap.done >= SNAP_MS) {
    for (let k = 0; k < 16; k++) { const q = view.Q[k]; if (Math.abs(q) < 1e-3) view.Q[k] = 0; else if (Math.abs(Math.abs(q) - 1) < 1e-3) view.Q[k] = Math.sign(q); }
    snap = null;
  }
}

function turnContinuously(plane, amount, deltaMs) {
  if (pages[pageIndex].w === null || snap) return;
  const cap = (TURN_DEGREES_PER_SECOND * Math.PI / 180) * (deltaMs / 1000);
  view.rotate(plane, Math.max(-cap, Math.min(cap, amount * cap)));
}

function resetView() {
  snap = null;
  view.Q = IDENTITY();
  graph.rotation.set(HOME_TURN.x, HOME_TURN.y, 0);
  if (!renderer.xr.isPresenting) placeCamera(screenDistance);
}

// ---- SWIM: a slab along the 4th direction -------------------------------------------

const swim = { on: false, w0: 1 };
const swimSlider = document.getElementById('swim');
const swimOn = document.getElementById('swim-on');
const swimValue = document.getElementById('swim-value');

function updateSwimUi() {
  swimOn.textContent = swim.on ? 'Swim: ON' : 'Swim: off';
  swimOn.classList.toggle('active', swim.on);
  swimSlider.value = String(swim.w0);
  const row = currentMapping()[3];
  const key = pageKeys[row.data];
  if (!swim.on || !key || !row.clean) { swimValue.textContent = swim.on ? '(mid-turn)' : ''; return; }
  const t = swim.w0 * row.sign;
  swimValue.textContent = `${METRICS[key].label} \u2248 ${formatValue(key, valueAt(key, t))}`;
}
swimOn.addEventListener('click', () => { swim.on = !swim.on; updateSwimUi(); vrPanelDirty = true; });
swimSlider.addEventListener('input', () => { swim.w0 = +swimSlider.value; swim.on = true; updateSwimUi(); });

function swimBy(amount, deltaMs) {
  if (pages[pageIndex].w === null) return;
  swim.on = true;
  swim.w0 = Math.max(-1, Math.min(1, swim.w0 + amount * SWIM_PER_SECOND * (deltaMs / 1000)));
  updateSwimUi();
}

// ---- The box-limits panel (dragging the walls) ------------------------------------------

const limitsPanel = document.getElementById('limits');
const limitsBody = document.getElementById('limits-body');

function wallText(key, which) {
  const v = formatValue(key, valueAt(key, limits[key][which]));
  const m = METRICS[key];
  const goodSide = which === 'green';
  // "better" side means >= for higher-is-better and <= for lower-is-better.
  const sign = (m.better === 'higher') === goodSide ? '\u2265' : '\u2264';
  return `${sign} ${v}`;
}

function buildLimitsPanel() {
  limitsBody.innerHTML = '';
  pageKeys.forEach((key) => {
    if (!key) return;
    const row = document.createElement('div');
    row.className = 'limit-row';
    row.innerHTML = `<div class="limit-name">${METRICS[key].label}</div>
      <label class="g"><input type="range" min="-1" max="1" step="0.01" value="${limits[key].green}"><span></span></label>
      <label class="r"><input type="range" min="-1" max="1" step="0.01" value="${limits[key].red}"><span></span></label>`;
    const [g, r] = row.querySelectorAll('input');
    const [gs, rs] = row.querySelectorAll('span');
    const refresh = () => { gs.textContent = 'green ' + wallText(key, 'green'); rs.textContent = 'red ' + wallText(key, 'red'); };
    g.addEventListener('input', () => { limits[key].green = +g.value; refresh(); writeBoxCorners(); });
    r.addEventListener('input', () => { limits[key].red = +r.value; refresh(); writeBoxCorners(); });
    refresh();
    limitsBody.appendChild(row);
  });
}
document.getElementById('limits-reset').addEventListener('click', () => {
  for (const key of Object.keys(limits)) limits[key] = { green: 0, red: 0 };
  buildLimitsPanel(); writeBoxCorners();
});
document.getElementById('limits-button').addEventListener('click', () => limitsPanel.classList.toggle('open'));
document.getElementById('limits-close').addEventListener('click', () => limitsPanel.classList.remove('open'));

// ---- "What you are looking at now" ------------------------------------------------------

let nowSignature = '';
function describeRow(out, row) {
  const key = pageKeys[row.data];
  if (!key) return { metric: 'nothing on this page', note: 'page 1 has three measurements only', reversed: false };
  const words = row.sign > 0 ? PLUS_WORDS : MINUS_WORDS;
  return { metric: METRICS[key].label, note: `${words[out]} = ${METRICS[key].short}${row.clean ? '' : ' (mid-turn)'}`, reversed: row.sign < 0 };
}

function boxMembers() {
  const green = [], red = [];
  for (let i = 0; i < N; i++) { if (insideGreen(i)) green.push(i); if (insideRed(i)) red.push(i); }
  return { green, red };
}

function updateNowPanel() {
  const rows = currentMapping();
  const hasW = pages[pageIndex].w !== null;
  const members = boxMembers();
  const signature = rows.map((r) => `${r.data}${r.sign}${r.clean}`).join('|') + pageIndex + members.green + '/' + members.red;
  if (signature === nowSignature) return;
  nowSignature = signature;
  vrPanelDirty = true;
  const table = document.getElementById('now-table');
  table.innerHTML = '';
  rows.forEach((row, out) => {
    const d = out === 3 && !hasW ? describeRow(out, { data: 3 }) : describeRow(out, row);
    const tr = document.createElement('tr');
    tr.innerHTML = `<td class="dir">${AXIS_WORDS[out]}</td><td><b>${d.metric}</b><br><span class="${d.reversed ? 'worse' : 'better'}">${d.note}</span></td>`;
    table.appendChild(tr);
  });
  const names = (list) => (list.length ? list.map((i) => models[i].name).join(', ') : 'nobody');
  document.getElementById('in-green').textContent = names(members.green);
  document.getElementById('in-red').textContent = names(members.red);
  legendItems.forEach((li, i) => {
    li.querySelector('.mark').textContent = members.green.includes(i) ? '\u2714' : members.red.includes(i) ? '\u2718' : '';
    li.querySelector('.mark').className = 'mark ' + (members.green.includes(i) ? 'g' : members.red.includes(i) ? 'r' : '');
  });
  updateSwimUi();
}

// ---- Legend, source line, hover card -------------------------------------------------

const legendList = document.getElementById('legend-list');
models.forEach((m, i) => {
  const li = document.createElement('li');
  li.innerHTML = `<span class="dot" style="background:${m.colour}"></span><span class="nm">${m.name}</span><span class="mark"></span>`;
  li.addEventListener('mouseenter', () => { lit = i; });
  li.addEventListener('mouseleave', () => { lit = -1; });
  legendList.appendChild(li);
});
const legendItems = [...legendList.children];
if (data.excluded.length) {
  document.getElementById('left-out').textContent = 'Left out (not in all three charts): ' + data.excluded.map((e) => e.name).join(', ');
}

const asOf = new Date(data.fetched_at_utc).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
document.getElementById('source').innerHTML =
  `Data: <a href="${data.source_url}" target="_blank" rel="noopener">${data.source_name}</a>` +
  `${data.intelligence_index_version ? ', Intelligence Index ' + data.intelligence_index_version : ''}, read on ${asOf}. ` +
  `Only the ${N} models that appear in all three of its headline charts (Intelligence, Time per Task, Cost per Task) are shown. ` +
  `The numbers are theirs, unchanged; the 4-D drawing is ours.`;
// Phones get a one-line version of the same credit.
document.getElementById('source').innerHTML = `<span class="long">${document.getElementById('source').innerHTML}</span>` +
  `<span class="short">Data: <a href="${data.source_url}" target="_blank" rel="noopener">${data.source_name}</a>, read ${asOf} \u00b7 the ${N} models in all 3 of its headline charts</span>`;

const card = document.getElementById('card');
let lit = -1, pinned = -1, hovered = -1, lastCardX = 0, lastCardY = 0;

function cardRows(i) {
  const first = pageKeys.filter(Boolean);
  return { m: models[i], first, rest: Object.keys(METRICS).filter((k) => !first.includes(k)) };
}

function boxWord(i) {
  if (insideGreen(i)) return '<div class="inbox g">\u2714 in the green box</div>';
  if (insideRed(i)) return '<div class="inbox r">\u2718 in the red box</div>';
  return '';
}

function showCard(i, x, y, pin = false) {
  const { m, first, rest } = cardRows(i);
  const row = (k, strong) => `<tr${strong ? '' : ' style="color:#5a6573"'}><td>${METRICS[k].label}</td><td class="v">${formatValue(k, m.values[k])}</td></tr>`;
  card.innerHTML = `<h3><span class="dot" style="background:${m.colour}"></span>${m.name}</h3>` +
    `<div class="who">${m.creator}${m.open_weights ? ' &middot; open weights' : ''}</div>${boxWord(i)}` +
    `<table>${first.map((k) => row(k, true)).join('')}${rest.map((k) => row(k, false)).join('')}</table>` +
    (pin ? `<a class="open" href="${m.url}" target="_blank" rel="noopener">This model on Artificial Analysis &#8599;</a>` : '');
  card.style.display = 'block';
  card.classList.toggle('pinned', pin);
  const w = card.offsetWidth, h = card.offsetHeight;
  card.style.left = Math.min(x + 18, window.innerWidth - w - 10) + 'px';
  card.style.top = Math.max(10, Math.min(y + 18, window.innerHeight - h - 10)) + 'px';
  lastCardX = x; lastCardY = y;
}
function hideCard() { card.style.display = 'none'; card.classList.remove('pinned'); }

// ---- Screen input ----------------------------------------------------------------

const raycaster = new THREE.Raycaster();
const mouse = new THREE.Vector2();
let drag = null;

function pickAt(clientX, clientY) {
  mouse.set((clientX / window.innerWidth) * 2 - 1, -(clientY / window.innerHeight) * 2 + 1);
  raycaster.setFromCamera(mouse, camera);
  const hit = raycaster.intersectObjects(balls.map((b) => b.mesh), false)[0];
  return hit ? hit.object.userData.index : -1;
}

const touches = new Map();
let pinch = null;
canvas.addEventListener('pointerdown', (e) => {
  touches.set(e.pointerId, { x: e.clientX, y: e.clientY });
  if (touches.size === 2) {
    const [a, b] = [...touches.values()];
    pinch = { start: Math.hypot(a.x - b.x, a.y - b.y), distance: camera.position.distanceTo(SCREEN_LOOK) };
    drag = null;
    return;
  }
  drag = { x: e.clientX, y: e.clientY, moved: 0 };
  canvas.setPointerCapture(e.pointerId);
});
const forget = (e) => { touches.delete(e.pointerId); if (touches.size < 2) pinch = null; };
canvas.addEventListener('pointercancel', (e) => { forget(e); drag = null; });
canvas.addEventListener('pointermove', (e) => {
  if (touches.has(e.pointerId)) touches.set(e.pointerId, { x: e.clientX, y: e.clientY });
  if (pinch && touches.size === 2) {
    const [a, b] = [...touches.values()];
    const now = Math.hypot(a.x - b.x, a.y - b.y);
    placeCamera(Math.max(4.5, Math.min(40, pinch.distance * pinch.start / Math.max(now, 1))));
    return;
  }
  if (drag) {
    const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    drag.moved += Math.abs(dx) + Math.abs(dy);
    drag.x = e.clientX; drag.y = e.clientY;
    if (drag.moved > 4) {
      canvas.classList.add('dragging');
      graph.rotation.y += dx * 0.008;
      graph.rotation.x = Math.max(-1.3, Math.min(1.3, graph.rotation.x + dy * 0.008));
    }
    return;
  }
  hovered = pickAt(e.clientX, e.clientY);
  if (pinned === -1) { if (hovered >= 0) showCard(hovered, e.clientX, e.clientY); else hideCard(); }
});
canvas.addEventListener('pointerup', (e) => {
  forget(e);
  canvas.classList.remove('dragging');
  if (drag && drag.moved <= 4) {
    const i = pickAt(e.clientX, e.clientY);
    if (i >= 0) { pinned = i; showCard(i, e.clientX, e.clientY, true); } else { pinned = -1; hideCard(); }
  }
  drag = null;
});
canvas.addEventListener('pointerleave', () => { hovered = -1; if (pinned === -1) hideCard(); });
canvas.addEventListener('wheel', (e) => {
  e.preventDefault();
  const offset = camera.position.clone().sub(SCREEN_LOOK);
  offset.setLength(Math.max(4.5, Math.min(40, offset.length() * (1 + Math.sign(e.deltaY) * 0.08))));
  camera.position.copy(SCREEN_LOOK).add(offset);
}, { passive: false });

document.getElementById('prev').addEventListener('click', () => setPage(pageIndex - 1));
document.getElementById('next').addEventListener('click', () => setPage(pageIndex + 1));
document.getElementById('swap-x').addEventListener('click', () => swapIntoView(0));
document.getElementById('swap-y').addEventListener('click', () => swapIntoView(1));
document.getElementById('swap-z').addEventListener('click', () => swapIntoView(2));
document.getElementById('reset').addEventListener('click', resetView);

const help = document.getElementById('help');
function openHelp(open) { help.classList.toggle('open', open); if (!open) localStorage.setItem('ai4d-help-seen', '1'); }
document.getElementById('help-button').addEventListener('click', () => openHelp(true));
document.getElementById('help-close').addEventListener('click', () => openHelp(false));
document.getElementById('help-close-top').addEventListener('click', () => openHelp(false));
help.addEventListener('click', (e) => { if (e.target === help) openHelp(false); });
if (!localStorage.getItem('ai4d-help-seen')) openHelp(true);

window.addEventListener('keydown', (e) => {
  if (e.target.tagName === 'INPUT') return;
  if (e.key === 'ArrowRight') setPage(pageIndex + 1);
  else if (e.key === 'ArrowLeft') setPage(pageIndex - 1);
  else if (e.key === '1') swapIntoView(0);
  else if (e.key === '2') swapIntoView(1);
  else if (e.key === '3') swapIntoView(2);
  else if (e.key === 'r' || e.key === 'R') resetView();
  else if (e.key === 'Escape') { openHelp(false); pinned = -1; hideCard(); }
  else if (e.key === '?') openHelp(true);
});

// ---- Layout: on phones the panels stack, and the graph is centred between them ----

const PHONE = () => window.innerWidth <= 700;
let screenDistance = SCREEN_CAMERA.length();

function layout() {
  const W = window.innerWidth, H = window.innerHeight;
  camera.aspect = W / H;
  renderer.setSize(W, H);
  const nowPanel = document.getElementById('now');
  if (PHONE()) {
    const topBottom = document.getElementById('top').getBoundingClientRect().bottom;
    nowPanel.style.top = (topBottom + 6) + 'px';
    const sourceTop = document.getElementById('source').getBoundingClientRect().top;
    document.getElementById('fourd').style.bottom = (H - sourceTop + 4) + 'px';
    const freeTop = nowPanel.getBoundingClientRect().bottom + 4;
    const freeBottom = document.getElementById('fourd').getBoundingClientRect().top - 4;
    const centre = (freeTop + freeBottom) / 2;
    camera.setViewOffset(W, H, 0, H / 2 - centre, W, H);
    // Back off until the whole box fits the narrow width and the free height.
    const halfAngle = Math.tan(THREE.MathUtils.degToRad(camera.fov / 2));
    const needWidth = 3.0 / (halfAngle * camera.aspect);
    const needHeight = 2.6 / (halfAngle * Math.max(0.2, (freeBottom - freeTop) / H));
    screenDistance = Math.max(needWidth, needHeight);
  } else {
    nowPanel.style.top = '';
    document.getElementById('fourd').style.bottom = '';
    camera.clearViewOffset();
    screenDistance = SCREEN_CAMERA.length();
  }
  camera.updateProjectionMatrix();
  if (!renderer.xr.isPresenting) placeCamera(screenDistance);
}

function placeCamera(distance) {
  const direction = SCREEN_CAMERA.clone().sub(SCREEN_LOOK).normalize();
  camera.position.copy(SCREEN_LOOK).addScaledVector(direction, distance);
  camera.lookAt(SCREEN_LOOK);
}

window.addEventListener('resize', layout);
window.visualViewport?.addEventListener('resize', layout);

// ---- VR: the button, the two hands, the info panel and the card ----------------------------

const vrButton = document.getElementById('enter-vr');
const vrNote = document.getElementById('vr-note');
if (navigator.xr) {
  navigator.xr.isSessionSupported('immersive-vr').then((ok) => {
    vrButton.disabled = !ok;
    document.getElementById('vr-box').classList.toggle('has-xr', ok);
    vrNote.textContent = ok ? 'Headset found: put it on and press Enter VR.' : 'No headset found. The screen version is the same graph.';
  }).catch(() => { vrNote.textContent = 'No headset found. The screen version is the same graph.'; });
} else {
  vrNote.textContent = window.isSecureContext ? 'No VR in this browser. The screen version is the same graph.' : 'VR needs https. The screen version works anyway.';
}
vrButton.addEventListener('click', async () => {
  if (renderer.xr.isPresenting) { renderer.xr.getSession().end(); return; }
  try {
    const session = await navigator.xr.requestSession('immersive-vr', { optionalFeatures: ['local-floor', 'bounded-floor'] });
    renderer.xr.setReferenceSpaceType('local-floor');
    await renderer.xr.setSession(session);
    vrButton.textContent = 'Leave VR';
    session.addEventListener('end', () => { vrButton.textContent = 'Enter VR'; });
  } catch (error) {
    vrNote.textContent = `Could not start VR: ${error.message}`;
  }
});

renderer.xr.addEventListener('sessionstart', () => {
  graph.position.set(0, 1.25, -1.25);
  graph.scale.setScalar(0.17);
  vrPanel.visible = true;
  vrPanelDirty = true;
});
renderer.xr.addEventListener('sessionend', () => {
  graph.position.set(0, 0, 0);
  graph.scale.setScalar(1);
  vrPanel.visible = false; vrCard.visible = false;
  layout();
});

function canvasPanel(widthPx, heightPx, widthM) {
  const c = document.createElement('canvas');
  c.width = widthPx; c.height = heightPx;
  const texture = new THREE.CanvasTexture(c);
  texture.colorSpace = THREE.SRGBColorSpace;
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(widthM, widthM * heightPx / widthPx),
    new THREE.MeshBasicMaterial({ map: texture, transparent: true }));
  mesh.visible = false;
  scene.add(mesh);
  return { mesh, ctx: c.getContext('2d'), texture, c };
}

function wrap(ctx, text, x, y, maxWidth, lineHeight) {
  let line = '';
  for (const word of text.split(' ')) {
    const test = line ? line + ' ' + word : word;
    if (ctx.measureText(test).width > maxWidth && line) { ctx.fillText(line, x, y); line = word; y += lineHeight; } else line = test;
  }
  if (line) ctx.fillText(line, x, y);
  return y + lineHeight;
}

const info = canvasPanel(1024, 900, 0.82);
const vrPanel = info.mesh;
vrPanel.position.set(-1.0, 1.42, -1.05);
vrPanel.rotation.y = 0.55;
let vrPanelDirty = true;

function drawVrPanel() {
  const { ctx, c, texture } = info;
  ctx.clearRect(0, 0, c.width, c.height);
  ctx.fillStyle = 'rgba(255,255,255,0.95)';
  ctx.beginPath(); ctx.roundRect(0, 0, c.width, c.height, 28); ctx.fill();
  ctx.fillStyle = '#1d2229'; ctx.font = '700 44px system-ui, sans-serif';
  ctx.fillText(`${pageIndex + 1} / ${pages.length}   ${pages[pageIndex].title}`, 36, 68);
  ctx.font = '500 30px system-ui, sans-serif'; ctx.fillStyle = '#5a6573';
  ctx.fillText('WHAT YOU ARE LOOKING AT NOW', 36, 124);
  const rows = currentMapping();
  const hasW = pages[pageIndex].w !== null;
  let y = 172;
  rows.forEach((row, out) => {
    const d = out === 3 && !hasW ? describeRow(out, { data: 3 }) : describeRow(out, row);
    ctx.fillStyle = '#5a6573'; ctx.font = '500 30px system-ui, sans-serif'; ctx.fillText(AXIS_WORDS[out], 36, y);
    ctx.fillStyle = '#1d2229'; ctx.font = '700 32px system-ui, sans-serif'; ctx.fillText(d.metric, 250, y);
    ctx.fillStyle = d.reversed ? '#a2502c' : '#2f7d3c'; ctx.font = '500 28px system-ui, sans-serif'; ctx.fillText(d.note, 250, y + 34);
    y += 80;
  });
  const members = boxMembers();
  const names = (list) => (list.length ? list.map((i) => models[i].name).join(', ') : 'nobody');
  ctx.font = '600 29px system-ui, sans-serif';
  ctx.fillStyle = '#1f6f30'; y = wrap(ctx, '\u2714 Green box: ' + names(members.green), 36, y + 4, c.width - 72, 36);
  ctx.fillStyle = '#a61e1e'; y = wrap(ctx, '\u2718 Red box: ' + names(members.red), 36, y, c.width - 72, 36);
  if (swim.on && hasW) { ctx.fillStyle = '#1c7ed6'; y = wrap(ctx, 'Swimming: ' + swimValue.textContent, 36, y, c.width - 72, 36); }
  ctx.fillStyle = '#2c3440'; ctx.font = '500 28px system-ui, sans-serif';
  y = wrap(ctx, pages[pageIndex].look_for, 36, y + 6, c.width - 72, 36);
  ctx.fillStyle = '#5a6573'; ctx.font = '500 25px system-ui, sans-serif';
  wrap(ctx, 'A next page \u00b7 B previous \u00b7 right stick turns the box \u00b7 left stick: left-right turns through the 4th dimension, up-down swims along it, click = swim on/off \u00b7 X: 4th into left-right \u00b7 Y: reset',
    36, Math.max(y + 4, c.height - 100), c.width - 72, 32);
  texture.needsUpdate = true;
  vrPanelDirty = false;
}

const cardPanel = canvasPanel(720, 640, 0.5);
const vrCard = cardPanel.mesh;
vrCard.position.set(1.0, 1.42, -1.05);
vrCard.rotation.y = -0.55;
let vrCardFor = -1;

function drawVrCard(i) {
  const { ctx, c, texture } = cardPanel;
  const { m, first, rest } = cardRows(i);
  ctx.clearRect(0, 0, c.width, c.height);
  ctx.fillStyle = 'rgba(255,255,255,0.96)';
  ctx.beginPath(); ctx.roundRect(0, 0, c.width, c.height, 26); ctx.fill();
  ctx.fillStyle = m.colour; ctx.beginPath(); ctx.arc(44, 52, 18, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#1d2229'; ctx.font = '700 38px system-ui, sans-serif'; ctx.fillText(m.name, 76, 66);
  ctx.fillStyle = '#5a6573'; ctx.font = '500 26px system-ui, sans-serif';
  ctx.fillText(m.creator + (m.open_weights ? ' \u00b7 open weights' : ''), 76, 102);
  let y = 140;
  if (insideGreen(i)) { ctx.fillStyle = '#1f6f30'; ctx.font = '700 27px system-ui, sans-serif'; ctx.fillText('\u2714 in the green box', 30, y); y += 40; }
  else if (insideRed(i)) { ctx.fillStyle = '#a61e1e'; ctx.font = '700 27px system-ui, sans-serif'; ctx.fillText('\u2718 in the red box', 30, y); y += 40; }
  y += 10;
  [...first, ...rest].forEach((k, n) => {
    const strong = n < first.length;
    ctx.fillStyle = strong ? '#1d2229' : '#6a7480';
    ctx.font = `${strong ? 600 : 500} 27px system-ui, sans-serif`;
    ctx.fillText(METRICS[k].label, 30, y);
    const v = formatValue(k, m.values[k]);
    ctx.fillText(v, c.width - 30 - ctx.measureText(v).width, y);
    y += 43;
  });
  texture.needsUpdate = true;
  vrCardFor = i;
}

const BUTTON = { TRIGGER: 0, SQUEEZE: 1, STICK: 3, LOWER: 4, UPPER: 5 };
const hands = [0, 1].map((index) => {
  const grip = renderer.xr.getControllerGrip(index);
  const controller = renderer.xr.getController(index);
  scene.add(grip); scene.add(controller);
  const body = new THREE.Mesh(new THREE.CapsuleGeometry(0.011, 0.075, 4, 8), new THREE.MeshLambertMaterial({ color: 0x8899bb }));
  body.rotation.x = Math.PI / 2;
  grip.add(body);
  const ray = new THREE.Line(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(), new THREE.Vector3(0, 0, -1)]),
    new THREE.LineBasicMaterial({ color: 0x3b6fb0 }));
  ray.scale.z = 2; ray.visible = false;
  controller.add(ray);
  return { controller, ray, previous: [] };
});
const vrRay = new THREE.Raycaster();

function readControllers(deltaMs) {
  const session = renderer.xr.getSession();
  if (!session) return;
  let pointedAt = -1;
  for (const source of session.inputSources) {
    if (!source.gamepad) continue;
    const isRight = source.handedness === 'right';
    const hand = hands[isRight ? 1 : 0];
    const pad = source.gamepad;
    const buttons = pad.buttons.map((b) => b.pressed);
    const pressed = (i) => buttons[i] && !hand.previous[i];
    const ax = pad.axes[2] ?? 0, ay = pad.axes[3] ?? 0;
    const dead = 0.15;
    if (isRight) {
      if (Math.abs(ax) > dead) graph.rotation.y += ax * 1.4 * (deltaMs / 1000);
      if (Math.abs(ay) > dead) graph.rotation.x = Math.max(-1.3, Math.min(1.3, graph.rotation.x + ay * (deltaMs / 1000)));
      if (pressed(BUTTON.LOWER)) setPage(pageIndex + 1);
      if (pressed(BUTTON.UPPER)) setPage(pageIndex - 1);
      hand.ray.visible = true;
      const origin = new THREE.Vector3().setFromMatrixPosition(hand.controller.matrixWorld);
      const direction = new THREE.Vector3(0, 0, -1).transformDirection(hand.controller.matrixWorld).normalize();
      vrRay.set(origin, direction);
      const hit = vrRay.intersectObjects(balls.map((b) => b.mesh), false)[0];
      pointedAt = hit ? hit.object.userData.index : -1;
      if (pointedAt >= 0 && pointedAt !== vrCardFor) pad.hapticActuators?.[0]?.pulse?.(0.3, 30);
    } else {
      if (Math.abs(ax) > dead) turnContinuously('xw', ax, deltaMs);
      if (Math.abs(ay) > dead) { swimBy(-ay, deltaMs); vrPanelDirty = true; }
      if (pressed(BUTTON.STICK)) { swim.on = !swim.on; updateSwimUi(); vrPanelDirty = true; }
      if (pressed(BUTTON.LOWER)) swapIntoView(0);
      if (pressed(BUTTON.UPPER)) resetView();
    }
    hand.previous = buttons;
  }
  lit = pointedAt;
  if (pointedAt >= 0) { if (pointedAt !== vrCardFor || vrPanelDirty) drawVrCard(pointedAt); vrCard.visible = true; }
  else { vrCard.visible = false; vrCardFor = -1; }
}

// ---- The frame loop ---------------------------------------------------------------

const tmp = new THREE.Vector3(), tmp2 = new THREE.Vector3();
let previousTime = performance.now();

renderer.setAnimationLoop((time) => {
  const deltaMs = Math.min(100, time - previousTime);
  previousTime = time;

  if (renderer.xr.isPresenting) readControllers(deltaMs);
  advanceSnap(deltaMs);

  if (glide) {
    glide.t = Math.min(1, glide.t + deltaMs / GLIDE_MS);
    const e = easeInOut(glide.t);
    for (let k = 0; k < N * 4; k++) modelShown[k] = glide.from[k] + (modelTarget[k] - glide.from[k]) * e;
    if (glide.t >= 1) glide = null;
  }
  points4.set(modelShown, P_MODELS * 4);

  // The swim slab is a slice of the VIEW's 4th direction: a cube at w = w0.
  const hasW = pages[pageIndex].w !== null;
  for (let k = 0; k < 8; k++) points4.set([k & 1 ? 1 : -1, k & 2 ? 1 : -1, k & 4 ? 1 : -1, swim.w0], (P_SLAB + k) * 4);

  view.projectAll(points4, out3, outW, outScale);    // the ONE projection pass

  // The slab cube lives in view space, so project its corners without Q.
  const sSlab = (EYE + 1) / (EYE - swim.w0);
  for (let k = 0; k < 8; k++) {
    const o = (P_SLAB + k) * 3;
    out3[o] = (k & 1 ? 1 : -1) * sSlab; out3[o + 1] = (k & 2 ? 1 : -1) * sSlab; out3[o + 2] = (k & 4 ? 1 : -1) * sSlab;
  }

  const highlight = lit >= 0 ? lit : (pinned >= 0 ? pinned : hovered);
  for (let i = 0; i < N; i++) {
    const o = i * 3, s = outScale[i];
    const radius = 0.075 * s;
    const b = balls[i];
    b.mesh.position.set(out3[o], out3[o + 1], out3[o + 2]);
    b.mesh.scale.setScalar(radius);
    b.label.position.set(out3[o], out3[o + 1] + radius + 0.12, out3[o + 2]);
    let opacity = 1;
    if (swim.on && hasW) opacity = slabVisibility(outW[i], swim.w0, SLAB);
    if (highlight >= 0 && highlight !== i) opacity = Math.min(opacity, 0.25);
    b.material.opacity = opacity;
    b.label.material.opacity = opacity;
    b.material.emissive.setHex(highlight === i ? 0x333333 : 0x000000);
    legendItems[i].classList.toggle('lit', highlight === i);
    // The stem drops straight down to the floor of the box at the ball's own 4-D depth.
    stemPositions.set([out3[o], out3[o + 1], out3[o + 2], out3[o], -s, out3[o + 2]], i * 6);
  }
  stemGeometry.attributes.position.needsUpdate = true;

  const dims = hasW ? 4 : 3;
  drawBox(frame, P_FRAME, dims);
  drawBox(greenBox, P_GREEN, dims);
  drawBox(redBox, P_RED, dims);
  drawBox(slabBox, P_SLAB, 3);
  slabBox.faces.visible = slabBox.edges.visible = swim.on && hasW;
  greenLabel.position.set(out3[(P_GREEN + 15) * 3], out3[(P_GREEN + 15) * 3 + 1] + 0.25, out3[(P_GREEN + 15) * 3 + 2]);
  redLabel.position.set(out3[P_RED * 3], out3[P_RED * 3 + 1] - 0.25, out3[P_RED * 3 + 2]);

  const po = P_ORIGIN * 3;
  for (let a = 0; a < 4; a++) {
    const pt = (P_TIPS + a) * 3;
    axisPositions.set([out3[po], out3[po + 1], out3[po + 2], out3[pt], out3[pt + 1], out3[pt + 2]], a * 6);
    const label = axisLabels[a];
    if (label) {
      tmp.set(out3[pt], out3[pt + 1], out3[pt + 2]);
      tmp2.set(out3[po], out3[po + 1], out3[po + 2]);
      const along = tmp.clone().sub(tmp2);
      label.visible = along.length() > 0.2;
      label.position.copy(tmp).add(along.setLength(0.15 + label.scale.x * 0.1));
    }
  }
  axisGeometry.attributes.position.needsUpdate = true;

  updateNowPanel();
  if (renderer.xr.isPresenting && vrPanelDirty) drawVrPanel();
  renderer.render(scene, camera);
});

// ---- Start ------------------------------------------------------------------------

const fromHash = /#page-(\d+)/.exec(location.hash);
setPage(fromHash ? Math.min(pages.length, Math.max(1, +fromHash[1])) - 1 : 0);
window.__ai4d = { setPage, swapIntoView, resetView, view, models, limits, swim, boxMembers, get pageIndex() { return pageIndex; } };
