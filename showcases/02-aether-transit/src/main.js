import '@fontsource/cormorant-garamond/latin-500.css';
import '@fontsource/cormorant-garamond/latin-500-italic.css';
import '@fontsource/newsreader/latin-400.css';
import '@fontsource/newsreader/latin-400-italic.css';
import '@fontsource/fragment-mono/latin-400.css';
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import {
  System,
  SpriteRenderer,
  Emitter,
  Rate,
  Span,
  Position,
  Mass,
  Radius,
  Life,
  Body,
  Alpha,
  Scale,
  Color,
  RandomDrift,
  SphereZone,
} from 'three-nebula';
import Lenis from 'lenis';
import { chapterAim } from './hold.js';

const reduceMq = matchMedia('(prefers-reduced-motion: reduce)');
const narrowMq = matchMedia('(max-width: 800px)');
const canvas = document.querySelector('#bay');
const chapters = [...document.querySelectorAll('[data-beat]')];
const links = [...document.querySelectorAll('nav a')];
const colophon = document.querySelector('#colophon');

let reduce = reduceMq.matches;
let narrow = narrowMq.matches;
let shown = 0;
let dirty = true;
let nebulaFailed = false;

function mistSprite() {
  const c = document.createElement('canvas');
  c.width = c.height = 64;
  const g = c.getContext('2d');
  const rad = g.createRadialGradient(32, 32, 0, 32, 32, 32);
  rad.addColorStop(0, 'rgba(255,255,255,0.95)');
  rad.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = rad;
  g.fillRect(0, 0, 64, 64);
  const map = new THREE.CanvasTexture(c);
  map.colorSpace = THREE.SRGBColorSpace;
  const material = new THREE.SpriteMaterial({
    map,
    color: 0xa8dce2,
    transparent: true,
    depthWrite: false,
    blending: THREE.NormalBlending,
    opacity: 0.85,
  });
  return new THREE.Sprite(material);
}

function plates(kind) {
  document.body.classList.add(kind);
}

function measure() {
  const lead = window.innerHeight * 0.42;
  return chapters.map((el, i) => {
    const start = el.offsetTop - lead;
    const next = chapters[i + 1];
    const end = (next ? next.offsetTop : el.offsetTop + el.offsetHeight) - lead;
    return { start, end };
  });
}

function keys() {
  if (narrow) {
    return [
      { pos: [0.05, 0.22, 3.5], look: [0, 0.02, 0] },
      { pos: [0, 0.12, 2.55], look: [0, 0, 0] },
      { pos: [0.08, 0.22, 2.1], look: [0, 0.04, 0] },
    ];
  }
  // Beat 0 frames the lunar sample as a crisp hero subject (not distant fog).
  return [
    { pos: [0.55, 0.28, 3.35], look: [-0.35, 0.02, 0] },
    { pos: [-0.12, 0.18, 2.45], look: [-0.4, 0.02, 0] },
    { pos: [-0.28, 0.24, 2.55], look: [-0.2, 0.04, 0] },
  ];
}

function sampleKeys(t) {
  const frames = keys();
  const n = frames.length - 1;
  const x = Math.min(n, Math.max(0, t));
  const i = Math.min(n - 1, Math.floor(x));
  const f = x >= n ? 1 : x - i;
  const a = frames[i];
  const b = frames[Math.min(n, i + 1)];
  const mix = (p, q) => p + (q - p) * f;
  return {
    pos: a.pos.map((v, k) => mix(v, b.pos[k])),
    look: a.look.map((v, k) => mix(v, b.look[k])),
  };
}

async function boot() {
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({
      canvas,
      antialias: !narrow,
      alpha: false,
      powerPreference: narrow ? 'low-power' : 'default',
    });
  } catch {
    plates('no-webgl');
    return;
  }
  if (!renderer.getContext()) {
    plates('no-webgl');
    return;
  }

  renderer.setClearColor(0x060708, 1);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.18;
  document.body.classList.add('bay-on');

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x060708);
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.52;
  pmrem.dispose();

  const camera = new THREE.PerspectiveCamera(30, 1, 0.08, 60);
  scene.add(new THREE.HemisphereLight(0x243a3e, 0x060708, 0.62));
  const key = new THREE.DirectionalLight(0xe8f7f8, 3.8);
  key.position.set(2.4, 4.2, 3.8);
  const fill = new THREE.DirectionalLight(0xa06848, 0.72);
  fill.position.set(-3.2, 1.4, 2.6);
  const rim = new THREE.DirectionalLight(0xb4e0e4, 1.85);
  rim.position.set(-2.0, 2.6, -3.2);
  const ember = new THREE.PointLight(0xc4623a, 0, 3.2);
  ember.position.set(0.15, 0.22, 0.85);
  scene.add(key, fill, rim, ember);

  const rock = new THREE.Group();
  const instrument = new THREE.Group();
  scene.add(rock, instrument);

  const loader = new GLTFLoader();
  const fit = async (pivot, url, miss) => {
    try {
      const gltf = await loader.loadAsync(url);
      const root = gltf.scene;
      const box = new THREE.Box3().setFromObject(root);
      const size = box.getSize(new THREE.Vector3());
      const center = box.getCenter(new THREE.Vector3());
      const max = Math.max(size.x, size.y, size.z) || 1;
      const s = 1.55 / max;
      root.scale.setScalar(s);
      root.position.copy(center).multiplyScalar(-s);
      pivot.add(root);
      dirty = true;
    } catch {
      plates(miss);
    }
  };
  await Promise.all([
    fit(rock, '/models/moon_rock/moon_rock_01_1k.gltf', 'miss-sample'),
    fit(instrument, '/models/spacecraft_instrument/vintage_spacecraft_instrument_1k.gltf', 'miss-instrument'),
  ]);

  const emitter = new Emitter();
  emitter
    .setRate(new Rate(new Span(narrow ? 2 : 4, narrow ? 4 : 7), new Span(0.14, 0.22)))
    .setInitializers([
      new Position(new SphereZone(0.35, 0.08, 0.9, narrow ? 1.6 : 2.4)),
      new Mass(1),
      new Radius(0.35, 0.95),
      new Life(3.5, 5.5),
      new Body(mistSprite()),
    ])
    .setBehaviours([
      new Alpha(0.04, 0.16),
      new Scale(0.75, 0.55),
      new Color('#163840', '#7eb8be'),
      new RandomDrift(0.04, 0.02, 0.035, 0.35),
    ])
    .emit();

  const system = new System();
  const sprites = new SpriteRenderer(scene, THREE);
  system.addRenderer(sprites).addEmitter(emitter).emit({});
  const openOnCloud = !location.hash || location.hash === '#deep-field';
  if (openOnCloud) {
    for (let i = 0; i < 28; i++) system.update(0.0167);
  }
  if (reduce || !openOnCloud) emitter.stopEmit();

  let cloud = openOnCloud && !reduce;
  const lenis = reduce ? null : new Lenis({ lerp: 0.08, anchors: true });

  function resize() {
    narrow = narrowMq.matches;
    const w = window.innerWidth;
    const h = window.innerHeight;
    camera.aspect = w / Math.max(1, narrow ? h * 0.46 : h);
    camera.updateProjectionMatrix();
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, narrow ? 1 : 1.5));
    renderer.setSize(w, narrow ? h * 0.46 : h, false);
    dirty = true;
  }

  function park(pivot, beat) {
    const d = shown - beat;
    // Rock (beat 0) stays visible in the first viewport; instrument (beat 2) later.
    pivot.visible = Math.abs(d) < 1.15;
    pivot.position.x = (narrow ? 0 : -0.35) + d * (narrow ? -1.35 : -1.75);
    pivot.position.y = beat === 0 ? 0.02 : 0;
    pivot.rotation.y = 0.55 - d * 0.35;
  }

  function apply() {
    const frame = sampleKeys(shown);
    camera.position.set(frame.pos[0], frame.pos[1], frame.pos[2]);
    camera.lookAt(frame.look[0], frame.look[1], frame.look[2]);
    park(rock, 0);
    park(instrument, 2);
    ember.intensity = Math.max(0, Math.min(1, (shown - 1.4) / 0.35)) * 7;
    const current = Math.round(shown);
    chapters.forEach((el, i) => el.classList.toggle('is-on', i === current));
    links.forEach((a, i) => {
      if (i === current) a.setAttribute('aria-current', 'true');
      else a.removeAttribute('aria-current');
    });
    const close = colophon.getBoundingClientRect().top < window.innerHeight * 0.5;
    document.body.classList.toggle('at-close', close && narrow);
    if (!reduce && cloud !== shown < 0.58) {
      cloud = shown < 0.58;
      if (cloud) emitter.emit();
      else emitter.stopEmit();
    }
  }

  let last = performance.now();
  function frame(now) {
    requestAnimationFrame(frame);
    if (document.hidden) return;
    const dt = Math.min(0.05, (now - last) / 1000);
    last = now;
    if (lenis) lenis.raf(now);
    const aim = chapterAim(measure(), lenis ? lenis.animatedScroll : window.scrollY);
    if (reduce && !dirty && Math.abs(aim - shown) < 0.001) return;
    const k = reduce ? 1 : 1 - Math.exp(-4.5 * dt);
    shown += (aim - shown) * k;
    apply();
    if (!reduce && !nebulaFailed) {
      Promise.resolve(system.tick(dt)).catch((err) => {
        nebulaFailed = true;
        console.error(err);
      });
    }
    const closed = document.body.classList.contains('at-close');
    if (!(narrow && closed)) renderer.render(scene, camera);
    dirty = false;
  }

  resize();
  const hashed = location.hash ? document.querySelector(location.hash) : null;
  if (hashed && chapters.includes(hashed)) {
    if (lenis) lenis.scrollTo(hashed, { immediate: true });
    else hashed.scrollIntoView();
  }
  shown = chapterAim(measure(), lenis ? lenis.animatedScroll : window.scrollY);
  apply();
  window.addEventListener('resize', resize);
  narrowMq.addEventListener('change', resize);
  reduceMq.addEventListener('change', () => {
    reduce = reduceMq.matches;
    if (reduce) emitter.stopEmit();
    else emitter.emit();
    cloud = !reduce;
    dirty = true;
  });
  canvas.addEventListener('webglcontextlost', (event) => {
    event.preventDefault();
    plates('no-webgl');
  });
  window.addEventListener('pagehide', () => {
    system.destroy();
    scene.environment?.dispose();
    renderer.dispose();
    lenis?.destroy();
  });
  requestAnimationFrame(frame);
}

if (canvas.getContext) await boot();
else plates('no-webgl');
