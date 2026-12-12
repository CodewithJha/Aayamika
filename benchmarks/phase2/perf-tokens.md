# Phase 2 — perf and token measurement (2026-12-12)

Not field CWV. Not a Phase 3 run. Sites were not redesigned.

Host: Cursor `cursor-ide-browser` (Electron). One site at a time: control `vite preview` :5173, then treatment `vite preview` :4173. Servers stopped after sampling.

## Tokens — still blocked

No Cursor / agent token API in this host’s tool list (`TOKEN_EFFICIENCY.md` §11: telemetry is not a v1 feature).

**Not invented.** What would measure it:

- Cursor session usage UI (input/output tokens for the run), if a human copies the number
- Static size of loaded skill files (`wc -l` / bytes), not session tokens
- `npm run build` gzip as a **site** cost proxy, not an agent-token proxy

Phase 1 wall clocks remain the only effort numbers: control ~12 min stamped / ~20–25 with write-up; treatment ~17 min.

## Bundle bytes (`npm run build`, Vite gzip)

| | Control (vanilla three.js) | Treatment (React + R3F, rebuilt 2026-12-12) |
|---|---|---|
| JS | `app-hkB8Veno.js` **496.63 kB** (gzip **125.32 kB**) | `index-BAbjE4Nx.js` 176.61 (58.05 gzip) + `Product-O3PCJ7fD.js` 852.81 (228.89 gzip) = **1029.42 kB** / **286.94 kB** gzip |
| CSS | 5.64 kB (1.95 gzip) | 12.94 kB (2.88 gzip) |

Phase 1 treatment evidence recorded **1030.93 kB / 286.96 kB gzip** (single JS figure). This rebuild is the same order of magnitude; chunk split differs. Use Vite’s printed gzip, not Python `gzip.compress`.

Fonts (treatment): self-hosted Fraunces + Instrument Sans woff/woff2; not summed into the JS figure.

## Lab navigation (localhost preview, Electron)

`PerformanceObserver({type, buffered:true})` via `browser_cdp` `Runtime.evaluate`. `getEntriesByType('largest-contentful-paint')` was **empty** on both. CDP `Performance.getMetrics` needs `Performance.enable` first (empty array without it).

| | Control `/product.html?id=lane` | Treatment `/product/lane-sofa` |
|---|---|---|
| FCP | 228 ms | 112 ms |
| Lab LCP (last PO entry) | **228 ms**, size 29123 | **192 ms**, size 9096 (also 112 ms / 6368) |
| Lab CLS (sum of buffered layout-shift, no recent input) | 0 entries | **0.044** (0.000015 + 0.044085 + 0.000056) |
| INP / Event Timing / FID | **empty after `browser_click`** | **empty** (no interaction sampled) |
| Long task | 72 ms @ 115.5 ms | 52 ms @ 254.3 ms |
| Navigation TTFB / DCL / load | 7.3 / 188 / 1237 ms | 4.3 / 47.9 / 48.7 ms (SPA shell; Product chunk is a later resource) |
| JS heap used (CDP, this slice) | 4.55 MB | 7.08 MB |
| innerWidth × innerHeight / dpr | 646×716 / 2 (not the 1280×800 matrix) | 1920×1080 / 2 (not emulated) |

Phase 1 treatment heap ~19–33 MB was a **dev/HMR** session, not this preview slice. Do not average them.

**These LCP/CLS numbers are localhost lab, unthrottled, Electron webview, mixed viewports.** They are not field p75 and are not comparable to a phone on a network. INP stays **blocked**. Orbit FPS stays **blocked** (`browser_drag` refused; CDP `Input.*` denied). Physical mobile stays **blocked**.

## Still blocked

- Host-reported **tokens**
- **INP** (no Event Timing entries)
- Orbit **drag pixels** and orbit **FPS**
- Physical-device GPU
- Field LCP/CLS/INP

## How to measure next time

1. `npm run build` — Vite gzip for JS/CSS (both sides, same command).
2. Lab LCP/CLS: `PerformanceObserver` buffered, not `getEntriesByType('largest-contentful-paint')`.
3. INP: only if Event Timing entries with `interactionId` exist after real pointer/key input; still not field INP.
4. Tokens: human-copied session usage, or keep `blocked`.
