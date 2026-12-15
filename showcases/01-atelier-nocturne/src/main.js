import "@fontsource/fraunces/latin-300.css";
import "@fontsource/fraunces/latin-500.css";
import "@fontsource/instrument-sans/latin-400.css";
import "@fontsource/instrument-sans/latin-500.css";
import "@google/model-viewer";
import Lenis from "lenis";
import "lenis/dist/lenis.css";
import "./styles.css";

const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
const viewer = document.querySelector("#vessel");
const status = document.querySelector("#status");
const fallback = document.querySelector("#fallback");

function showFallback() {
  viewer.hidden = true;
  fallback.hidden = false;
  status.hidden = true;
}

viewer.addEventListener("error", (event) => {
  if (!event.detail || event.detail.type === "loadfailure") showFallback();
});
viewer.addEventListener("load", () => {
  status.hidden = true;
});

const orbits = ["22deg 68deg auto", "90deg 72deg auto", "160deg 74deg auto"];
let orbitIndex = 0;

function setOrbit(value) {
  viewer.cameraOrbit = value;
  if (reduce.matches) viewer.jumpCameraToGoal();
}

document.querySelector("#turn").addEventListener("click", () => {
  viewer.autoRotate = false;
  orbitIndex = (orbitIndex + 1) % orbits.length;
  setOrbit(orbits[orbitIndex]);
});

document.querySelector("#front").addEventListener("click", () => {
  orbitIndex = 0;
  setOrbit(orbits[0]);
  if (!reduce.matches) viewer.autoRotate = true;
});

if (!reduce.matches) {
  viewer.autoRotate = true;
  viewer.rotationPerSecond = "6deg";
  new Lenis({ autoRaf: true, anchors: true });
}

const links = [...document.querySelectorAll("[data-chapter]")];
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
