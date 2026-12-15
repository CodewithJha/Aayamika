// Hero is Khronos IridescentDishWithOlives.glb (CC-BY-4.0, Wayfair / Eric Chadwick).
// Lighting uses three.js RoomEnvironment. Bloom and chroma are postprocessing.
// Scroll is Lenis. No authored meshes or shader programs.

import * as THREE from 'three'
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js'
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js'
import {
  BloomEffect,
  ChromaticAberrationEffect,
  EffectComposer,
  EffectPass,
  RenderPass,
} from 'postprocessing'
import Lenis from 'lenis'
import 'lenis/dist/lenis.css'

const MODEL_URL = '/models/IridescentDishWithOlives.glb'
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches
const forceFallback = new URLSearchParams(location.search).has('nowebgl')

const canvas = document.querySelector('#stage')
const fallback = document.querySelector('#fallback')
const meter = document.querySelector('#meter')

const lookAt = new THREE.Vector3(0, 0.1, 0)

function hasWebGL2() {
  try {
    return !!document.createElement('canvas').getContext('webgl2')
  } catch {
    return false
  }
}

function showFallback() {
  if (canvas) canvas.hidden = true
  if (fallback) fallback.hidden = false
  if (meter) meter.hidden = true
}

function nativeProgress() {
  const limit = document.documentElement.scrollHeight - window.innerHeight
  return limit > 0 ? window.scrollY / limit : 0
}

function boot() {
  const renderer = new THREE.WebGLRenderer({
    canvas,
    antialias: false,
    alpha: false,
    powerPreference: 'high-performance',
    stencil: false,
  })
  renderer.outputColorSpace = THREE.SRGBColorSpace
  renderer.toneMapping = THREE.ACESFilmicToneMapping
  renderer.toneMappingExposure = 1.05
  renderer.setClearColor(0x070807, 1)

  const scene = new THREE.Scene()
  scene.background = new THREE.Color(0x070807)

  const pmrem = new THREE.PMREMGenerator(renderer)
  const room = new RoomEnvironment()
  const envTarget = pmrem.fromScene(room, 0.04)
  scene.environment = envTarget.texture
  scene.environmentIntensity = 1.15
  room.traverse((obj) => {
    obj.geometry?.dispose()
    const materials = obj.material
      ? (Array.isArray(obj.material) ? obj.material : [obj.material])
      : []
    for (const material of materials) material.dispose()
  })
  pmrem.dispose()

  const key = new THREE.DirectionalLight(0xfff6e4, 2.4)
  key.position.set(1.6, 2.8, 1.4)
  const rim = new THREE.DirectionalLight(0xd6ff00, 1.35)
  rim.position.set(-2.4, 1.1, -1.6)
  scene.add(key, rim)

  const camera = new THREE.PerspectiveCamera(26.2, 1, 0.05, 20)

  const composer = new EffectComposer(renderer, { multisampling: 0 })
  composer.addPass(new RenderPass(scene, camera))
  const bloom = new BloomEffect({
    intensity: 0.42,
    luminanceThreshold: 0.72,
    luminanceSmoothing: 0.22,
    mipmapBlur: true,
    radius: 0.38,
    levels: 5,
  })
  const fringe = new THREE.Vector2(0.0006, 0.0003)
  const chroma = new ChromaticAberrationEffect({
    offset: fringe,
    radialModulation: true,
    modulationOffset: 0.2,
  })
  composer.addPass(new EffectPass(camera, bloom, chroma))

  const pointer = { x: fringe.x, y: fringe.y }
  let lenis = null
  let rafId = 0
  let stopped = false
  let modelRoot = null

  canvas.dataset.motion = reduce ? 'reduced' : 'full'
  canvas.dataset.model = 'pending'

  function radius() {
    return window.innerWidth < 800 ? 1.62 : 1.28
  }

  function resize() {
    const width = canvas.clientWidth
    const height = canvas.clientHeight
    if (!width || !height) return
    const dprCap = window.innerWidth < 800 ? 1 : 1.25
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, dprCap))
    camera.aspect = width / height
    camera.updateProjectionMatrix()
    composer.setSize(width, height)
  }

  function apply(progress) {
    const t = progress < 0 ? 0 : progress > 1 ? 1 : progress
    const dist = radius()
    const stand = 0.55
    camera.position.set(Math.sin(stand) * dist, 0.5, Math.cos(stand) * dist)
    camera.lookAt(lookAt)
    const yaw = t * Math.PI * 2
    if (modelRoot) modelRoot.rotation.y = yaw
    if (!reduce) {
      fringe.x += (pointer.x - fringe.x) * 0.08
      fringe.y += (pointer.y - fringe.y) * 0.08
    }
    if (meter) meter.style.transform = `scaleX(${t})`
    canvas.dataset.progress = t.toFixed(3)
    canvas.dataset.turn = yaw.toFixed(3)
    canvas.dataset.yaw = yaw.toFixed(3)
    canvas.dataset.fringe = fringe.x.toFixed(4)
  }

  function draw(now) {
    const progress = lenis && typeof lenis.progress === 'number' ? lenis.progress : nativeProgress()
    apply(progress)
    if (modelRoot) composer.render()
    void now
  }

  function frame(now) {
    if (stopped || document.hidden) {
      rafId = 0
      return
    }
    rafId = requestAnimationFrame(frame)
    if (lenis) lenis.raf(now)
    draw(now)
  }

  function stop() {
    if (stopped) return
    stopped = true
    if (rafId) cancelAnimationFrame(rafId)
    rafId = 0
    lenis?.destroy()
    lenis = null
    envTarget.dispose()
    scene.environment = null
    if (modelRoot) {
      modelRoot.traverse((obj) => {
        obj.geometry?.dispose()
        const materials = obj.material
          ? (Array.isArray(obj.material) ? obj.material : [obj.material])
          : []
        for (const material of materials) {
          for (const value of Object.values(material)) {
            if (value && value.isTexture) value.dispose()
          }
          material.dispose()
        }
      })
    }
    bloom.dispose()
    chroma.dispose()
    composer.dispose()
    renderer.dispose()
  }

  if (!reduce) {
    lenis = new Lenis({ lerp: 0.085, smoothWheel: true, syncTouch: false })
    document.addEventListener('click', (event) => {
      const target = event.target
      const link = target instanceof Element ? target.closest('a[href^="#"]') : null
      if (!link) return
      const id = link.getAttribute('href')
      if (!id || id === '#') return
      const el = document.querySelector(id)
      if (!el) return
      event.preventDefault()
      lenis.scrollTo(el, { offset: -72 })
    })
    window.addEventListener('pointermove', (event) => {
      pointer.x = (event.clientX / window.innerWidth - 0.5) * 0.012
      pointer.y = (event.clientY / window.innerHeight - 0.5) * 0.008
    }, { passive: true })
    document.addEventListener('visibilitychange', () => {
      if (!document.hidden && !rafId && !stopped) rafId = requestAnimationFrame(frame)
    })
  } else {
    window.addEventListener('scroll', () => draw(performance.now()), { passive: true })
  }

  window.addEventListener('resize', () => {
    resize()
    if (reduce || !rafId) draw(performance.now())
  })

  canvas.addEventListener('webglcontextlost', (event) => {
    event.preventDefault()
    stop()
    showFallback()
  }, { once: true })

  window.addEventListener('pagehide', stop)

  const loader = new GLTFLoader()
  loader.load(MODEL_URL, (gltf) => {
    if (stopped) return
    const root = gltf.scene
    const cameras = []
    root.traverse((obj) => {
      if (obj.isCamera) cameras.push(obj)
    })
    for (const embedded of cameras) embedded.removeFromParent()
    scene.add(root)
    modelRoot = root
    canvas.dataset.model = 'ready'
    resize()
    draw(performance.now())
  }, undefined, () => {
    canvas.dataset.model = 'error'
    stop()
    showFallback()
  })

  resize()
  apply(0)
  const hash = location.hash
  if (hash.length > 1) {
    const target = document.querySelector(hash)
    if (target) {
      if (lenis) lenis.scrollTo(target, { offset: -72, immediate: true })
      else target.scrollIntoView()
    }
  }
  if (!reduce) rafId = requestAnimationFrame(frame)
}

if (forceFallback || !canvas || !hasWebGL2()) {
  showFallback()
} else {
  try {
    boot()
  } catch (err) {
    console.error(err)
    showFallback()
  }
}
