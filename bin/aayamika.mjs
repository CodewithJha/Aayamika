#!/usr/bin/env node
/**
 * Aayamika CLI — zero-dependency installer for the dimension-first 3D web design skill.
 * Usage: npx aayamika | npx aayamika init [--target …] [--global] [--dest …] [--force]
 */
import { spawnSync } from "node:child_process";
import {
  cpSync,
  existsSync,
  mkdirSync,
  readFileSync,
  rmSync,
  statSync,
} from "node:fs";
import { homedir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = dirname(fileURLToPath(import.meta.url));
const PKG_ROOT = resolve(__dirname, "..");
const SKILL_REL = join(".agents", "skills", "aayamika");
const SKILL_SRC = join(PKG_ROOT, SKILL_REL);

const VERSION = readPackageVersion();
const TARGETS = new Set(["universal", "cursor", "claude", "codex"]);

function readPackageVersion() {
  try {
    const pkg = JSON.parse(readFileSync(join(PKG_ROOT, "package.json"), "utf8"));
    return pkg.version || "0.0.0";
  } catch {
    return "0.0.0";
  }
}

function die(msg, code = 1) {
  console.error(`error: ${msg}`);
  process.exit(code);
}

function usage() {
  console.log(`Aayamika ${VERSION} — dimension-first 3D web design skill for AI coding agents

Usage:
  npx aayamika
  npx aayamika init [options]
  aayamika --help
  aayamika --version

Options:
  --target <universal|cursor|claude|codex>
                          Install target (default: universal)
                            universal / codex → .agents/skills/aayamika
                            cursor            → .cursor/skills/aayamika
                            claude            → .claude/skills/aayamika
  --global                Install under $HOME instead of the current project
  --dest <dir>            Explicit install directory (overrides --target/--global)
  --force                 Overwrite an existing install directory
  -h, --help              Show this help
  -v, --version           Print version

Examples:
  npx aayamika
  npx aayamika init --target cursor
  npx aayamika init --target claude --global
  npx aayamika init --dest ./skills/aayamika --force
`);
}

function parseArgs(argv) {
  const opts = {
    command: "init",
    target: "universal",
    dest: null,
    global: false,
    force: false,
    help: false,
    version: false,
  };

  const args = [...argv];
  if (args.length === 0) {
    return opts;
  }

  const first = args[0];
  if (first === "init" || first === "install") {
    opts.command = "init";
    args.shift();
  } else if (first === "help") {
    opts.help = true;
    return opts;
  } else if (first === "version") {
    opts.version = true;
    return opts;
  } else if (!first.startsWith("-")) {
    die(`unknown command '${first}' (try: init, --help)`);
  }

  while (args.length) {
    const a = args.shift();
    switch (a) {
      case "-h":
      case "--help":
        opts.help = true;
        break;
      case "-v":
      case "--version":
        opts.version = true;
        break;
      case "--global":
        opts.global = true;
        break;
      case "--force":
        opts.force = true;
        break;
      case "--target": {
        const v = args.shift();
        if (!v) die("--target requires a value");
        opts.target = v;
        break;
      }
      case "--dest": {
        const v = args.shift();
        if (!v) die("--dest requires a value");
        opts.dest = v;
        break;
      }
      default:
        die(`unknown option: ${a} (try --help)`);
    }
  }

  return opts;
}

function resolveDefaultDest(target, useGlobal) {
  const home = homedir();
  const cwd = process.cwd();
  switch (target) {
    case "universal":
    case "codex":
      return useGlobal
        ? join(home, ".agents", "skills", "aayamika")
        : join(cwd, ".agents", "skills", "aayamika");
    case "cursor":
      return useGlobal
        ? join(home, ".cursor", "skills", "aayamika")
        : join(cwd, ".cursor", "skills", "aayamika");
    case "claude":
      return useGlobal
        ? join(home, ".claude", "skills", "aayamika")
        : join(cwd, ".claude", "skills", "aayamika");
    default:
      die(`unknown --target '${target}' (expected universal|cursor|claude|codex)`);
  }
}

function copySkill(src, dest, force) {
  if (!existsSync(join(src, "SKILL.md"))) {
    die(`skill source missing SKILL.md at ${src}`);
  }
  if (existsSync(dest)) {
    if (!force) {
      die(
        `destination already exists: ${dest}\n       re-run with --force to overwrite`,
      );
    }
    rmSync(dest, { recursive: true, force: true });
  }
  mkdirSync(dirname(dest), { recursive: true });
  cpSync(src, dest, { recursive: true });
}

function runSelfCheck(dest) {
  const script = join(dest, "scripts", "search_resources.py");
  if (!existsSync(script)) {
    console.warn("⚠ search_resources.py missing — skipped self-check");
    return;
  }
  const probe = spawnSync("python3", ["--version"], { encoding: "utf8" });
  if (probe.error || probe.status !== 0) {
    console.warn("⚠ python3 not found — skipped self-check");
    return;
  }
  process.stdout.write("→ Running search_resources.py --self-check\n");
  const result = spawnSync("python3", [script, "--self-check"], {
    encoding: "utf8",
  });
  if (result.status !== 0) {
    if (result.stdout) process.stderr.write(result.stdout);
    if (result.stderr) process.stderr.write(result.stderr);
    die("search_resources.py --self-check failed");
  }
  console.log("✓ Self-check passed");
}

function printSuccess(dest, target, useGlobal) {
  const globalNote = useGlobal ? " (global)" : "";
  console.log(`
╔══════════════════════════════════════════════════════════════╗
║  Aayamika installed                                          ║
╚══════════════════════════════════════════════════════════════╝

  Version     : ${VERSION}
  Destination : ${dest}
  Entry point : ${join(dest, "SKILL.md")}
  Target      : ${target}${globalNote}

  Try one of these next:

    make a 3D website for a music producer
    make a luxury watch store website
    ek perfume brand ka immersive website banao

  Docs: https://github.com/CodewithJha/Aayamika#readme
`);
}

function main() {
  const opts = parseArgs(process.argv.slice(2));

  if (opts.help) {
    usage();
    process.exit(0);
  }
  if (opts.version) {
    console.log(VERSION);
    process.exit(0);
  }
  if (opts.command !== "init") {
    die(`unknown command '${opts.command}'`);
  }
  if (!TARGETS.has(opts.target)) {
    die(
      `unknown --target '${opts.target}' (expected universal|cursor|claude|codex)`,
    );
  }
  if (!existsSync(SKILL_SRC) || !statSync(SKILL_SRC).isDirectory()) {
    die(`bundled skill not found at ${SKILL_SRC}`);
  }

  const dest = resolve(opts.dest || resolveDefaultDest(opts.target, opts.global));

  console.log(`Aayamika ${VERSION}`);
  console.log(`  target=${opts.target}  dest=${dest}`);
  console.log(`→ Installing skill from package → ${dest}`);

  copySkill(SKILL_SRC, dest, opts.force);
  if (!existsSync(join(dest, "SKILL.md"))) {
    die(`install incomplete: ${join(dest, "SKILL.md")} missing`);
  }

  runSelfCheck(dest);
  printSuccess(dest, opts.target, opts.global);
}

main();
