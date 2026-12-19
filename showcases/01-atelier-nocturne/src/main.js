import "@fontsource/fraunces/latin-300.css";
import "@fontsource/fraunces/latin-500.css";
import "@fontsource/instrument-sans/latin-400.css";
import "@fontsource/instrument-sans/latin-500.css";
import Lenis from "lenis";
import "lenis/dist/lenis.css";
import WebGLFluid from "webgl-fluid";
import "./styles.css";

const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
const canvas = document.querySelector("#sillage");
const status = document.querySelector("#status");
const fallback = document.querySelector("#fallback");
const diffuseBtn = document.querySelector("#diffuse");

function showFallback() {
  canvas.hidden = true;
  fallback.hidden = false;
  status.hidden = true;
  diffuseBtn.disabled = true;
}

function canWebGL() {
  try {
    const probe = document.createElement("canvas");
    return !!(probe.getContext("webgl2") || probe.getContext("webgl"));
  } catch {
    return false;
  }
}

function goldSplat() {
  // Dye values used directly by webgl-fluid (same scale as its HSV→RGB * 0.15 path).
  // Warm luminous gold/amber — readable against ink BACK_COLOR.
  return { r: 0.38, g: 0.22, b: 0.06 };
}

function fireMouse(type, offsetX, offsetY, target = canvas) {
  const ev = new MouseEvent(type, { bubbles: true, cancelable: true });
  Object.defineProperty(ev, "offsetX", { get: () => offsetX });
  Object.defineProperty(ev, "offsetY", { get: () => offsetY });
  target.dispatchEvent(ev);
}

function pulseDiffuse() {
  if (canvas.hidden) return;
  const w = canvas.clientWidth;
  const h = canvas.clientHeight;
  const points = [0.22, 0.38, 0.55, 0.72].map((t, i) => ({
    x: w * t,
    y: h * 0.48 + (i % 2 ? 14 : -12),
  }));
  fireMouse("mousedown", points[0].x, points[0].y);
  points.forEach((p, i) => {
    window.setTimeout(() => {
      fireMouse("mousemove", p.x, p.y);
      if (i === points.length - 1) fireMouse("mouseup", p.x, p.y, window);
    }, 40 + i * 50);
  });
}

if (!canWebGL()) {
  showFallback();
} else {
  try {
    WebGLFluid(canvas, {
      TRIGGER: "hover",
      IMMEDIATE: !reduce.matches,
      AUTO: !reduce.matches,
      INTERVAL: 3800,
      SIM_RESOLUTION: 128,
      DYE_RESOLUTION: reduce.matches ? 256 : 768,
      DENSITY_DISSIPATION: 0.42,
      VELOCITY_DISSIPATION: 0.14,
      PRESSURE: 0.85,
      CURL: 32,
      SPLAT_RADIUS: 0.55,
      SPLAT_FORCE: 9200,
      SPLAT_COUNT: 14,
      SPLAT_COLOR: goldSplat(),
      SHADING: true,
      COLORFUL: false,
      PAUSED: reduce.matches,
      BACK_COLOR: { r: 10, g: 9, b: 8 },
      TRANSPARENT: false,
      BLOOM: !reduce.matches,
      BLOOM_INTENSITY: 1.35,
      BLOOM_THRESHOLD: 0.32,
      SUNRAYS: false,
    });
    status.hidden = true;
    // Opening splat so first paint shows legible gold sillage, not empty ink.
    if (!reduce.matches) window.setTimeout(pulseDiffuse, 280);
  } catch {
    showFallback();
  }
}

diffuseBtn.addEventListener("click", pulseDiffuse);

if (!reduce.matches) {
  new Lenis({ autoRaf: true, anchors: true });
}

const links = [...document.querySelectorAll("[data-chapter]")];
const orbit = document.querySelector(".orbit");
const spy = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      const id = "#" + entry.target.id;
      links.forEach((link) => {
        if (link.getAttribute("href") === id) link.setAttribute("aria-current", "true");
        else link.removeAttribute("aria-current");
      });
    });
  },
  { rootMargin: "-45% 0px -45% 0px" },
);
links.forEach((link) => {
  const section = document.querySelector(link.getAttribute("href"));
  if (section) spy.observe(section);
});

const stage = document.querySelector(".stage");
if (stage && orbit) {
  new IntersectionObserver(
    ([entry]) => {
      orbit.hidden = !entry.isIntersecting;
    },
    { threshold: 0.15 },
  ).observe(stage);
}
