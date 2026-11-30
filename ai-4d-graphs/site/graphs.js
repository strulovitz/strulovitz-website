/*
================================================================================
 graphs.js  --  AI MODELS IN 4-D: the drawing engine
================================================================================

 WHAT THIS FILE DOES
 Reads data/latest.json (written by tools/fetch_artificial_analysis.py) and
 draws it as a four-dimensional scatter graph, on a flat screen and in a VR
 headset, from the SAME scene (one world, two bodies - the AI Panorama rule).

 THE IDEA IN FOUR LINES
 Every model is one ball. Its place in the box is three measurements:
   left-right = cost per task, up-down = intelligence, near-far = time per task.
 The fourth measurement of the current page is the fourth coordinate, w, and
 w becomes visible as SIZE. The 4-D rotation maths is AI Panorama's own
 (lib/fourd.js, copied unchanged); turning in the XW / YW / ZW planes swaps
 the fourth measurement into a real direction.

 ONE DIFFERENCE FROM AI PANORAMA, ON PURPOSE: positions are projected
 straight along w (a parallel projection), not with the tesseract's
 perspective. AI Panorama's perspective pulls far-in-w nodes toward the middle,
 which is beautiful for a map of ideas but a lie for a chart of numbers: a
 ball's height must show its intelligence exactly. So w changes ONLY the size.
 At rest the tesseract's two cubes therefore sit exactly on top of each other;
 the moment you turn through the 4th dimension the second cube slides out.

 ONE DIRECTION RULE FOR EVERY AXIS: the good end is +1. Right, up, near and
 bigger always mean better, whatever the measurement. So the corner (1,1,1,1)
 is the dream model, marked by the green star.

 THIS FILE KNOWS NOTHING ABOUT ANY PARTICULAR MODEL OR MEASUREMENT. Pages,
 labels, units and directions all come from the data file, so adding a page
 or a measurement is an edit to the fetcher only.

 Two kinds of turning, kept apart on purpose:
   - turning the BOX in ordinary 3-D (drag, right stick) = rotating the group;
   - turning THROUGH THE 4TH DIMENSION (buttons, left stick) = the 4x4 matrix Q.
 Keeping them apart means Q stays a clean "which measurement is where" table,
 so the "what you are looking at now" panel can always say it in words.
================================================================================
*/

import * as THREE from './vendor/three.module.min.js';
import { View4D } from './lib/fourd.js';

const data = await (await fetch('data/latest.json', { cache: 'no-cache' })).json();
const models = data.models;
const N = models.length;
const METRICS = data.metrics;
const BASE = [data.base_axes.x, data.base_axes.y, data.base_axes.z];

// ---- Small helpers -------------------------------------------------------------

const AXIS_WORDS = ['left-right', 'up-down', 'near-far', 'size'];
const PLUS_WORDS = ['right', 'up', 'near', 'bigger'];
const MINUS_WORDS = ['left', 'down', 'far', 'smaller'];
const SNAP_MS = 750;
const GLIDE_MS = 650;
const TURN_DEGREES_PER_SECOND = 25;     // comfort cap, same as AI Panorama
const TIP = 1.16;                        // axis tips stand a little past the box

function numeric(key, value) {
  if (value === null || value === undefined) return null;
  const m = METRICS[key];
  if (m.scale === 'date') return Date.parse(value) / 86400000;
  if (m.scale === 'log') return Math.log10(value);
  return value;
}

function formatValue(key, v) {
  if (v === null || v === undefined) return 'no data';
  const f = METRICS[key].format;
  if (f === 'date') {
    const d = new Date(v + 'T00:00:00Z');
    return d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' });
  }
  if (f === 'tokens') {
    if (v >= 1e6) return (v / 1e6).toFixed(v >= 1e7 ? 0 : 2).replace(/\.?0+$/, '') + 'M tokens';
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

/** The range of one measurement over the models on this page. */
function rangeOf(key) {
  const values = models.map((m) => numeric(key, m.values[key])).filter((x) => x !== null);
  let lo = Math.min(...values), hi = Math.max(...values);
  const raw = { lo, hi };
  if (hi - lo < 1e-9) { lo -= 1; hi += 1; }
  const pad = (hi - lo) * 0.06;
  return { lo: lo - pad, hi: hi + pad, raw };
}

/** One measurement of one model, as a coordinate from -1 (worst) to +1 (best). */
function coordinate(key, value, range) {
  const n = numeric(key, value);
  if (n === null) return null;
  let t = ((n - range.lo) / (range.hi - range.lo)) * 2 - 1;
  if (METRICS[key].better === 'lower') t = -t;
  return t;
}

function worstAndBest(key) {
  const vals = models.map((m) => m.values[key]).filter((x) => x !== null && x !== undefined);
  const nums = vals.map((v) => numeric(key, v));
  const iMin = nums.indexOf(Math.min(...nums)), iMax = nums.indexOf(Math.max(...nums));
  const low = vals[iMin], high = vals[iMax];
  return METRICS[key].better === 'lower' ? [high, low] : [low, high];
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
const SCREEN_CAMERA = new THREE.Vector3(0, 0.1, 7.3);
const SCREEN_LOOK = new THREE.Vector3(0, -0.12, 0);
camera.position.copy(SCREEN_CAMERA);
camera.lookAt(SCREEN_LOOK);

const graph = new THREE.Group();
graph.rotation.order = 'YXZ';
const HOME_TURN = { x: 0.2, y: -0.55 };
graph.rotation.set(HOME_TURN.x, HOME_TURN.y, 0);
scene.add(graph);

const view = new View4D({ eyeDistance: 4 });

// ---- Text labels drawn on canvases -------------------------------------------------

function makeLabel(text, { height = 0.15, colour = null, bold = false, ink = '#1d2229', background = 'rgba(255,255,255,0.82)' } = {}) {
  const c = document.createElement('canvas');
  const ctx = c.getContext('2d');
  const font = `${bold ? 700 : 500} 44px system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`;
  ctx.font = font;
  const padding = 14, swatch = colour ? 34 : 0;
  const width = Math.ceil(ctx.measureText(text).width) + padding * 2 + swatch;
  c.width = width; c.height = 64;
  ctx.font = font;
  if (background) {
    ctx.fillStyle = background;
    ctx.beginPath(); ctx.roundRect(0, 4, width, 56, 14); ctx.fill();
  }
  if (colour) {
    ctx.fillStyle = colour;
    ctx.beginPath(); ctx.arc(padding + 12, 32, 12, 0, Math.PI * 2); ctx.fill();
  }
  ctx.fillStyle = ink;
  ctx.textBaseline = 'middle';
  ctx.fillText(text, padding + swatch, 33);
  const texture = new THREE.CanvasTexture(c);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.anisotropy = 4;
  const sprite = new THREE.Sprite(new THREE.SpriteMaterial({ map: texture, depthWrite: false, transparent: true }));
  sprite.scale.set(height * (width / 64), height, 1);
  sprite.renderOrder = 2;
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
  graph.add(mesh);
  const label = makeLabel(m.name, { height: 0.115 });
  graph.add(label);
  return { mesh, material, label };
});

const stemPositions = new Float32Array(N * 6);
const stemGeometry = new THREE.BufferGeometry();
stemGeometry.setAttribute('position', new THREE.BufferAttribute(stemPositions, 3));
const stems = new THREE.LineSegments(stemGeometry, new THREE.LineBasicMaterial({ color: 0x8a939e, transparent: true, opacity: 0.7 }));
graph.add(stems);

// ---- The frame: a tesseract (16 corners, 32 edges) and the four data axes --------------------

const corners = [];
for (let k = 0; k < 16; k++) corners.push([k & 1 ? 1 : -1, k & 2 ? 1 : -1, k & 4 ? 1 : -1, k & 8 ? 1 : -1]);
const edges = [];
for (let a = 0; a < 16; a++) for (let bit = 0; bit < 4; bit++) { const b = a ^ (1 << bit); if (a < b) edges.push([a, b]); }

const framePositions = new Float32Array(edges.length * 6);
const frameGeometry = new THREE.BufferGeometry();
frameGeometry.setAttribute('position', new THREE.BufferAttribute(framePositions, 3));
graph.add(new THREE.LineSegments(frameGeometry, new THREE.LineBasicMaterial({ color: 0xa4adb8 })));

const axisPositions = new Float32Array(4 * 6);
const axisGeometry = new THREE.BufferGeometry();
axisGeometry.setAttribute('position', new THREE.BufferAttribute(axisPositions, 3));
const axisLines = new THREE.LineSegments(axisGeometry, new THREE.LineBasicMaterial({ color: 0x39414c }));
graph.add(axisLines);
let axisLabels = [null, null, null, null];
let starLabel = null;

// All 4-D points in one array, projected in ONE pass per frame (AI Panorama's rule):
//   models | 16 tesseract corners | origin corner + 4 axis tips | best corner
const P_MODELS = 0, P_CORNERS = N, P_ORIGIN = N + 16, P_TIPS = N + 17, P_STAR = N + 21;
const COUNT = N + 22;
const points4 = new Float32Array(COUNT * 4);
const out3 = new Float32Array(COUNT * 3);
const outW = new Float32Array(COUNT);
const outScale = new Float32Array(COUNT);

// ---- Pages ------------------------------------------------------------------------

const pages = data.pages;
let pageIndex = 0;
let pageKeys = [];        // the four measurement keys of this page (w may be null)
let glide = null;         // { from: Float32Array, to: Float32Array, t }
const modelTarget = new Float32Array(N * 4);
const modelShown = new Float32Array(N * 4);
let firstPage = true;

function setPage(index) {
  pageIndex = (index + pages.length) % pages.length;
  const page = pages[pageIndex];
  pageKeys = [...BASE, page.w];
  const hasW = page.w !== null;
  const ranges = pageKeys.map((k) => (k ? rangeOf(k) : null));

  for (let i = 0; i < N; i++) {
    for (let a = 0; a < 4; a++) {
      const key = pageKeys[a];
      const c = key ? coordinate(key, models[i].values[key], ranges[a]) : 0;
      modelTarget[i * 4 + a] = c === null ? 0 : c;
    }
  }
  // The frame: a full tesseract when there is a 4th measurement, a plain cube when not.
  corners.forEach((c, k) => {
    const o = (P_CORNERS + k) * 4;
    points4[o] = c[0]; points4[o + 1] = c[1]; points4[o + 2] = c[2]; points4[o + 3] = hasW ? c[3] : 0;
  });
  const originW = hasW ? -1 : 0;
  points4.set([-1, -1, -1, originW], P_ORIGIN * 4);
  for (let a = 0; a < 4; a++) {
    const tip = [-1, -1, -1, originW];
    tip[a] = TIP;
    if (a === 3 && !hasW) tip[3] = 0;
    points4.set(tip, (P_TIPS + a) * 4);
  }
  points4.set([1, 1, 1, hasW ? 1 : 0], P_STAR * 4);

  // Without a 4th measurement there is nothing to turn through: straighten Q.
  if (!hasW) { view.Q = new Float64Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]); snap = null; }

  // Labels on the axis tips: name, worst value -> best value.
  axisLabels.forEach(dispose);
  axisLabels = pageKeys.map((key, a) => {
    if (!key) return null;
    const [worst, best] = worstAndBest(key);
    const label = makeLabel(`${METRICS[key].label}  ${formatValue(key, worst)} \u2192 ${formatValue(key, best)} (${METRICS[key].short})`,
      { height: 0.15, bold: true, background: 'rgba(255,255,255,0.9)' });
    graph.add(label);
    return label;
  });
  dispose(starLabel);
  starLabel = makeLabel('\u2605 best at everything', { height: 0.14, bold: true, ink: '#1f7a35', background: 'rgba(230,248,233,0.92)' });
  graph.add(starLabel);

  if (firstPage) { modelShown.set(modelTarget); firstPage = false; glide = null; }
  else glide = { from: Float32Array.from(modelShown), t: 0 };

  // The page's words.
  document.getElementById('page-title').textContent = `${pageIndex + 1}. ${page.title}`;
  document.getElementById('page-count').textContent = `${pageIndex + 1} / ${pages.length}`;
  document.getElementById('look-for').textContent = page.look_for;
  ['swap-x', 'swap-y', 'swap-z'].forEach((id) => { document.getElementById(id).disabled = !hasW; });
  if (location.hash !== `#page-${pageIndex + 1}`) history.replaceState(null, '', `#page-${pageIndex + 1}`);
  nowSignature = '';
  vrPanelDirty = true;
  if (pinned !== -1) showCard(pinned, lastCardX, lastCardY, true);
}

// ---- Turning through the 4th dimension ---------------------------------------------

let snap = null;     // { plane, theta, done }

/** Which data measurement each view direction shows now, and whether it is reversed. */
function currentMapping() {
  const Q = view.Q;
  const rows = [];
  for (let out = 0; out < 4; out++) {
    let best = 0, bestAbs = -1;
    for (let j = 0; j < 4; j++) { const q = Q[j * 4 + out]; if (Math.abs(q) > bestAbs) { bestAbs = Math.abs(q); best = j; } }
    rows.push({ data: best, sign: Math.sign(Q[best * 4 + out]) || 1, clean: bestAbs > 0.9 });
  }
  return rows;
}

function swapIntoView(axis) {
  if (snap || pages[pageIndex].w === null) return;
  const sizeNow = currentMapping()[3];
  // Rotating by -sign*90 degrees in the (axis, w) plane brings whatever is SIZE
  // now into this direction with its good end positive, and sends what was
  // there into size. Pressing the same button again turns it straight back.
  snap = { plane: ['xw', 'yw', 'zw'][axis], theta: -sizeNow.sign * Math.PI / 2, done: 0 };
}

function easeInOut(t) { return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }

function advanceSnap(deltaMs) {
  if (!snap) return;
  const before = easeInOut(Math.min(snap.done / SNAP_MS, 1));
  snap.done += deltaMs;
  const after = easeInOut(Math.min(snap.done / SNAP_MS, 1));
  view.rotate(snap.plane, snap.theta * (after - before));
  if (snap.done >= SNAP_MS) {
    // Clean off the last crumbs of rounding so the matrix is an exact swap table.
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
  view.Q = new Float64Array([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]);
  graph.rotation.set(HOME_TURN.x, HOME_TURN.y, 0);
  if (!renderer.xr.isPresenting) { camera.position.copy(SCREEN_CAMERA); camera.lookAt(SCREEN_LOOK); }
}

// ---- "What you are looking at now" ------------------------------------------------------

let nowSignature = '';
function describeRow(out, row) {
  const key = pageKeys[row.data];
  if (!key) return { metric: 'nothing', note: 'all balls the same size: no 4th measurement on this page', reversed: false };
  const words = row.sign > 0 ? PLUS_WORDS : MINUS_WORDS;
  let range = '';
  if (out === 3) {
    const [worst, best] = worstAndBest(key);
    const [small, big] = row.sign > 0 ? [worst, best] : [best, worst];
    range = `: smallest ${formatValue(key, small)}, biggest ${formatValue(key, big)}`;
  }
  return {
    metric: METRICS[key].label,
    note: `${words[out]} = ${METRICS[key].short}${range}${row.clean ? '' : ' (mid-turn)'}`,
    reversed: row.sign < 0,
  };
}

function updateNowPanel() {
  const rows = currentMapping();
  const hasW = pages[pageIndex].w !== null;
  const signature = rows.map((r) => `${r.data}${r.sign}${r.clean}`).join('|') + pageIndex;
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
}

// ---- Legend, source line, hover card -------------------------------------------------

const legendList = document.getElementById('legend-list');
models.forEach((m, i) => {
  const li = document.createElement('li');
  li.innerHTML = `<span class="dot" style="background:${m.colour}"></span><span>${m.name}</span>`;
  li.addEventListener('mouseenter', () => { lit = i; });
  li.addEventListener('mouseleave', () => { lit = -1; });
  legendList.appendChild(li);
});
const legendItems = [...legendList.children];
if (data.excluded.length) {
  document.getElementById('left-out').textContent =
    'Left out (not in all three charts): ' + data.excluded.map((e) => e.name).join(', ');
}

const asOf = new Date(data.fetched_at_utc).toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
document.getElementById('source').innerHTML =
  `Data: <a href="${data.source_url}" target="_blank" rel="noopener">${data.source_name}</a>` +
  `${data.intelligence_index_version ? ', Intelligence Index ' + data.intelligence_index_version : ''}, read on ${asOf}. ` +
  `Only the ${N} models that appear in all three of its headline charts (Intelligence, Time per Task, Cost per Task) are shown. ` +
  `The numbers are theirs, unchanged; the 4-D drawing is ours.`;

const card = document.getElementById('card');
let lit = -1;          // highlighted model (hover or legend)
let pinned = -1;       // clicked model whose card stays open
let lastCardX = 0, lastCardY = 0;

function cardRows(i) {
  const m = models[i];
  const first = pageKeys.filter(Boolean);
  const rest = Object.keys(METRICS).filter((k) => !first.includes(k));
  return { m, first, rest };
}

function showCard(i, x, y, pin = false) {
  const { m, first, rest } = cardRows(i);
  const row = (k, strong) => `<tr${strong ? '' : ' style="color:#5a6573"'}><td>${METRICS[k].label}</td><td class="v">${formatValue(k, m.values[k])}</td></tr>`;
  card.innerHTML = `<h3><span class="dot" style="background:${m.colour}"></span>${m.name}</h3>` +
    `<div class="who">${m.creator}${m.open_weights ? ' &middot; open weights' : ''}</div>` +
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
let hovered = -1;

function pickAt(clientX, clientY) {
  mouse.set((clientX / window.innerWidth) * 2 - 1, -(clientY / window.innerHeight) * 2 + 1);
  raycaster.setFromCamera(mouse, camera);
  const hit = raycaster.intersectObjects(balls.map((b) => b.mesh), false)[0];
  return hit ? hit.object.userData.index : -1;
}

canvas.addEventListener('pointerdown', (e) => {
  drag = { x: e.clientX, y: e.clientY, moved: 0 };
  canvas.setPointerCapture(e.pointerId);
});
canvas.addEventListener('pointermove', (e) => {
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
  canvas.classList.remove('dragging');
  if (drag && drag.moved <= 4) {
    const i = pickAt(e.clientX, e.clientY);
    if (i >= 0) { pinned = i; showCard(i, e.clientX, e.clientY, true); }
    else { pinned = -1; hideCard(); }
  }
  drag = null;
});
canvas.addEventListener('pointerleave', () => { hovered = -1; if (pinned === -1) hideCard(); });
canvas.addEventListener('wheel', (e) => {
  e.preventDefault();
  const d = Math.max(3.2, Math.min(14, camera.position.length() * (1 + Math.sign(e.deltaY) * 0.08)));
  camera.position.setLength(d);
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

window.addEventListener('resize', () => {
  camera.aspect = window.innerWidth / window.innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(window.innerWidth, window.innerHeight);
});

// ---- VR: the button, the two hands, the info panel and the card ----------------------------

const vrButton = document.getElementById('enter-vr');
const vrNote = document.getElementById('vr-note');
if (navigator.xr) {
  navigator.xr.isSessionSupported('immersive-vr').then((ok) => {
    vrButton.disabled = !ok;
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

// In the headset the graph stands on a table in front of you, about a metre wide.
renderer.xr.addEventListener('sessionstart', () => {
  graph.position.set(0, 1.2, -1.15);
  graph.scale.setScalar(0.24);
  vrPanel.visible = true;
  vrPanelDirty = true;
});
renderer.xr.addEventListener('sessionend', () => {
  graph.position.set(0, 0, 0);
  graph.scale.setScalar(1);
  vrPanel.visible = false; vrCard.visible = false;
  camera.position.copy(SCREEN_CAMERA); camera.lookAt(SCREEN_LOOK);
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
  const words = text.split(' ');
  let line = '';
  for (const word of words) {
    const test = line ? line + ' ' + word : word;
    if (ctx.measureText(test).width > maxWidth && line) { ctx.fillText(line, x, y); line = word; y += lineHeight; }
    else line = test;
  }
  if (line) ctx.fillText(line, x, y);
  return y + lineHeight;
}

const info = canvasPanel(1024, 760, 0.82);
const vrPanel = info.mesh;
vrPanel.position.set(-0.98, 1.42, -1.05);
vrPanel.rotation.y = 0.55;
let vrPanelDirty = true;

function drawVrPanel() {
  const { ctx, c, texture } = info;
  ctx.clearRect(0, 0, c.width, c.height);
  ctx.fillStyle = 'rgba(255,255,255,0.95)';
  ctx.beginPath(); ctx.roundRect(0, 0, c.width, c.height, 28); ctx.fill();
  ctx.fillStyle = '#1d2229';
  ctx.font = '700 46px system-ui, sans-serif';
  ctx.fillText(`${pageIndex + 1} / ${pages.length}   ${pages[pageIndex].title}`, 36, 70);
  ctx.font = '500 32px system-ui, sans-serif';
  ctx.fillStyle = '#5a6573';
  ctx.fillText('WHAT YOU ARE LOOKING AT NOW', 36, 130);
  const rows = currentMapping();
  const hasW = pages[pageIndex].w !== null;
  let y = 180;
  rows.forEach((row, out) => {
    const d = out === 3 && !hasW ? describeRow(out, { data: 3 }) : describeRow(out, row);
    ctx.fillStyle = '#5a6573'; ctx.font = '500 32px system-ui, sans-serif';
    ctx.fillText(AXIS_WORDS[out], 36, y);
    ctx.fillStyle = '#1d2229'; ctx.font = '700 34px system-ui, sans-serif';
    ctx.fillText(d.metric, 230, y);
    ctx.fillStyle = d.reversed ? '#a2502c' : '#2f7d3c'; ctx.font = '500 30px system-ui, sans-serif';
    ctx.fillText(d.note, 230, y + 36);
    y += 84;
  });
  ctx.fillStyle = '#2c3440'; ctx.font = '500 30px system-ui, sans-serif';
  y = wrap(ctx, pages[pageIndex].look_for, 36, y + 6, c.width - 72, 38);
  ctx.fillStyle = '#5a6573'; ctx.font = '500 27px system-ui, sans-serif';
  wrap(ctx, 'A next page  \u00b7  B previous  \u00b7  right stick turns the box  \u00b7  left stick turns through the 4th dimension  \u00b7  X: 4th into left-right  \u00b7  Y: reset', 36, Math.max(y + 4, c.height - 70), c.width - 72, 34);
  texture.needsUpdate = true;
  vrPanelDirty = false;
}

const cardPanel = canvasPanel(720, 600, 0.5);
const vrCard = cardPanel.mesh;
vrCard.position.set(0.98, 1.42, -1.05);
vrCard.rotation.y = -0.55;
let vrCardFor = -1;

function drawVrCard(i) {
  const { ctx, c, texture } = cardPanel;
  const { m, first, rest } = cardRows(i);
  ctx.clearRect(0, 0, c.width, c.height);
  ctx.fillStyle = 'rgba(255,255,255,0.96)';
  ctx.beginPath(); ctx.roundRect(0, 0, c.width, c.height, 26); ctx.fill();
  ctx.fillStyle = m.colour; ctx.beginPath(); ctx.arc(44, 52, 18, 0, Math.PI * 2); ctx.fill();
  ctx.fillStyle = '#1d2229'; ctx.font = '700 38px system-ui, sans-serif';
  ctx.fillText(m.name, 76, 66);
  ctx.fillStyle = '#5a6573'; ctx.font = '500 26px system-ui, sans-serif';
  ctx.fillText(m.creator + (m.open_weights ? ' \u00b7 open weights' : ''), 76, 102);
  let y = 150;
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
      if (Math.abs(ay) > dead) graph.rotation.x = Math.max(-1.3, Math.min(1.3, graph.rotation.x + ay * 1.0 * (deltaMs / 1000)));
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
      if (Math.abs(ay) > dead) turnContinuously('zw', -ay, deltaMs);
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

const tmp = new THREE.Vector3();
let previousTime = performance.now();

renderer.setAnimationLoop((time) => {
  const deltaMs = Math.min(100, time - previousTime);
  previousTime = time;

  if (renderer.xr.isPresenting) readControllers(deltaMs);
  advanceSnap(deltaMs);

  // Balls glide to their new places when the page changes (Bible part 09 9.2.1:
  // the reader SEES the ranking change).
  if (glide) {
    glide.t = Math.min(1, glide.t + deltaMs / GLIDE_MS);
    const e = easeInOut(glide.t);
    for (let k = 0; k < N * 4; k++) modelShown[k] = glide.from[k] + (modelTarget[k] - glide.from[k]) * e;
    if (glide.t >= 1) glide = null;
  }
  points4.set(modelShown, P_MODELS * 4);

  view.projectAll(points4, out3, outW, outScale);    // the ONE projection pass
  // Parallel projection along w (see the top of this file): undo the
  // perspective factor so positions are the exact numbers; w only sets size.
  for (let k = 0; k < COUNT; k++) { const s = outScale[k]; out3[k * 3] /= s; out3[k * 3 + 1] /= s; out3[k * 3 + 2] /= s; }

  const highlight = lit >= 0 ? lit : (pinned >= 0 ? pinned : hovered);
  for (let i = 0; i < N; i++) {
    const o = i * 3;
    // Size from w: the worst model on this page is 3 times thinner than the best.
    const w = Math.max(-1.4, Math.min(1.4, outW[i]));
    const radius = 0.05 + 0.055 * (w + 1);
    const b = balls[i];
    b.mesh.position.set(out3[o], out3[o + 1], out3[o + 2]);
    b.mesh.scale.setScalar(radius);
    b.label.position.set(out3[o], out3[o + 1] + radius + 0.09, out3[o + 2]);
    const dim = highlight >= 0 && highlight !== i;
    b.material.opacity = dim ? 0.25 : 1;
    b.label.material.opacity = dim ? 0.25 : 1;
    b.material.emissive.setHex(highlight === i ? 0x333333 : 0x000000);
    legendItems[i].classList.toggle('lit', highlight === i);
    // The stem drops straight down to the floor of the box (view space).
    stemPositions.set([out3[o], out3[o + 1], out3[o + 2], out3[o], -1, out3[o + 2]], i * 6);
  }
  stemGeometry.attributes.position.needsUpdate = true;

  edges.forEach(([a, b], e) => {
    const pa = (P_CORNERS + a) * 3, pb = (P_CORNERS + b) * 3;
    framePositions.set([out3[pa], out3[pa + 1], out3[pa + 2], out3[pb], out3[pb + 1], out3[pb + 2]], e * 6);
  });
  frameGeometry.attributes.position.needsUpdate = true;

  const po = P_ORIGIN * 3;
  for (let a = 0; a < 4; a++) {
    const pt = (P_TIPS + a) * 3;
    axisPositions.set([out3[po], out3[po + 1], out3[po + 2], out3[pt], out3[pt + 1], out3[pt + 2]], a * 6);
    const label = axisLabels[a];
    if (label) {
      tmp.set(out3[pt], out3[pt + 1], out3[pt + 2]);
      const along = tmp.clone().sub(new THREE.Vector3(out3[po], out3[po + 1], out3[po + 2]));
      // The measurement that is SIZE right now has no direction in space, so
      // its axis has no length and no label; the side panel describes it.
      label.visible = along.length() > 0.35;
      label.position.copy(tmp).add(along.setLength(0.1 + label.scale.x * 0.12));
    }
  }
  axisGeometry.attributes.position.needsUpdate = true;
  const ps = P_STAR * 3;
  starLabel.position.set(out3[ps], out3[ps + 1] + 0.24, out3[ps + 2]);

  updateNowPanel();
  if (renderer.xr.isPresenting && vrPanelDirty) drawVrPanel();

  renderer.render(scene, camera);
});

// ---- Start ------------------------------------------------------------------------

const fromHash = /#page-(\d+)/.exec(location.hash);
setPage(fromHash ? Math.min(pages.length, Math.max(1, +fromHash[1])) - 1 : 0);
window.__ai4d = { setPage, swapIntoView, resetView, view, models, get pageIndex() { return pageIndex; } };
