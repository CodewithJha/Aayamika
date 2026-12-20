#!/usr/bin/env python3
"""Deterministic browser QA guardrail. Stdlib only.

Validates QA capture manifests (or a directory of PNGs) so agents cannot claim
pass on blank, solid-color, duplicate, reset-tab, wrong-port, or zero-canvas
evidence. Exit 0 on pass, 1 on fail.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import struct
import sys
import tempfile
import zlib
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

PNG_SIG = b"\x89PNG\r\n\x1a\n"
RESET_MARKERS = (
    "This hidden browser tab was reset",
    "reclaimed to free resources",
    "ERR_CONNECTION_REFUSED",
)
VITE_ERROR_MARKERS = (
    "[vite] Internal Server Error",
    "Failed to fetch dynamically imported module",
    "vite-error-overlay",
    "plugin:vite:",
)
# Luminance stddev below this ⇒ near-uniform / blank capture.
MIN_LUMA_STD = 8.0
# Per-stage luma std below this ⇒ blank/occluded <View> (even if page luma is high).
MIN_STAGE_LUMA_STD = 2.0
# Sample stride keeps large PNGs cheap while still catching solid frames.
SAMPLE_STRIDE = 8
# Reject empty / truncated PNG stubs.
MIN_PNG_BYTES = 64


def die(msg: str, code: int = 1) -> None:
    print(msg, file=sys.stderr)
    raise SystemExit(code)


def load_manifest(path: Path) -> list[dict[str, Any]]:
    if path.is_file():
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict) and "captures" in data:
            data = data["captures"]
        if not isinstance(data, list):
            die(f"manifest must be a JSON array or {{captures: [...]}}: {path}")
        return data
    if path.is_dir():
        # Directory mode: synthesize minimal entries from PNGs (file checks only).
        entries = []
        for png in sorted(path.rglob("*.png")):
            entries.append(
                {
                    "file": str(png.relative_to(path)),
                    "site": png.parent.name,
                    "viewport": "unknown",
                }
            )
        if not entries:
            die(f"no PNG captures under {path}")
        return entries
    die(f"manifest path not found: {path}")


def resolve_file(entry: dict[str, Any], base: Path) -> Path:
    rel = entry.get("file")
    if not rel:
        die("capture entry missing 'file'")
    candidate = Path(rel)
    if candidate.is_absolute():
        return candidate
    for root in (base, base.parent if base.is_file() else base):
        hit = (root if root.is_dir() else root.parent) / candidate
        if hit.is_file():
            return hit.resolve()
    # Also try cwd-relative
    cwd_hit = Path.cwd() / candidate
    if cwd_hit.is_file():
        return cwd_hit.resolve()
    return ((base if base.is_dir() else base.parent) / candidate).resolve()


def read_ihdr(data: bytes) -> tuple[int, int, int, int]:
    if len(data) < 33 or data[:8] != PNG_SIG:
        raise ValueError("not a PNG (bad signature)")
    length = struct.unpack(">I", data[8:12])[0]
    ctype = data[12:16]
    if ctype != b"IHDR" or length < 13:
        raise ValueError("missing IHDR")
    w, h, bit_depth, color_type = struct.unpack(">IIBB", data[16:26])
    if w < 1 or h < 1:
        raise ValueError(f"invalid IHDR size {w}x{h}")
    return w, h, bit_depth, color_type


def iter_idat(data: bytes) -> bytes:
    out = bytearray()
    i = 8
    n = len(data)
    while i + 12 <= n:
        length = struct.unpack(">I", data[i : i + 4])[0]
        ctype = data[i + 4 : i + 8]
        start = i + 8
        end = start + length
        if end + 4 > n:
            raise ValueError("truncated PNG chunk")
        chunk = data[start:end]
        if ctype == b"IDAT":
            out.extend(chunk)
        elif ctype == b"IEND":
            break
        i = end + 4
    if not out:
        raise ValueError("no IDAT")
    return bytes(out)


def paeth(a: int, b: int, c: int) -> int:
    p = a + b - c
    pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
    if pa <= pb and pa <= pc:
        return a
    if pb <= pc:
        return b
    return c


def decode_png_rgb(data: bytes) -> tuple[int, int, list[tuple[int, int, int]]]:
    """Decode PNG to sparse RGB samples. Supports 8-bit greyscale/RGB/RGBA (+tRNS skip)."""
    w, h, bit_depth, color_type = read_ihdr(data)
    if bit_depth != 8:
        raise ValueError(f"unsupported bit depth {bit_depth}")
    if color_type not in (0, 2, 4, 6):
        raise ValueError(f"unsupported color type {color_type}")
    channels = {0: 1, 2: 3, 4: 2, 6: 4}[color_type]
    raw = zlib.decompress(iter_idat(data))
    stride = w * channels
    expected = h * (1 + stride)
    if len(raw) < expected:
        raise ValueError("decompressed IDAT too short")
    prev = bytearray(stride)
    pixels: list[tuple[int, int, int]] = []
    offset = 0
    for y in range(h):
        filt = raw[offset]
        offset += 1
        row = bytearray(raw[offset : offset + stride])
        offset += stride
        for x in range(stride):
            left = row[x - channels] if x >= channels else 0
            up = prev[x]
            ul = prev[x - channels] if x >= channels else 0
            v = row[x]
            if filt == 0:
                pass
            elif filt == 1:
                v = (v + left) & 255
            elif filt == 2:
                v = (v + up) & 255
            elif filt == 3:
                v = (v + ((left + up) >> 1)) & 255
            elif filt == 4:
                v = (v + paeth(left, up, ul)) & 255
            else:
                raise ValueError(f"bad filter {filt}")
            row[x] = v
        prev = row
        if y % SAMPLE_STRIDE != 0:
            continue
        for x in range(0, w, SAMPLE_STRIDE):
            i = x * channels
            if color_type == 0:
                g = row[i]
                pixels.append((g, g, g))
            elif color_type == 2:
                pixels.append((row[i], row[i + 1], row[i + 2]))
            elif color_type == 4:
                g = row[i]
                pixels.append((g, g, g))
            else:
                pixels.append((row[i], row[i + 1], row[i + 2]))
    return w, h, pixels


def luma_std(pixels: list[tuple[int, int, int]]) -> float:
    if not pixels:
        return 0.0
    lumas = [0.2126 * r + 0.7152 * g + 0.0722 * b for r, g, b in pixels]
    mean = sum(lumas) / len(lumas)
    var = sum((v - mean) ** 2 for v in lumas) / len(lumas)
    return math.sqrt(var)


def url_port(url: str | None) -> int | None:
    if not url:
        return None
    parsed = urlparse(url)
    if parsed.scheme == "data":
        return None
    if parsed.port is not None:
        return parsed.port
    if parsed.scheme == "https":
        return 443
    if parsed.scheme == "http":
        return 80
    return None


def check_capture(
    entry: dict[str, Any],
    path: Path,
    hashes: dict[str, list[str]],
) -> list[dict[str, Any]]:
    issues: list[dict[str, Any]] = []
    label = entry.get("file") or str(path)

    def fail(code: str, msg: str) -> None:
        issues.append({"file": label, "code": code, "message": msg})

    if not path.is_file():
        fail("missing_file", f"file not found: {path}")
        return issues
    data = path.read_bytes()
    if not data:
        fail("empty_file", "PNG is empty")
        return issues
    if len(data) < MIN_PNG_BYTES:
        fail("tiny_file", f"PNG too small ({len(data)} < {MIN_PNG_BYTES} bytes)")

    try:
        w, h, _bit, _ct = read_ihdr(data)
    except ValueError as exc:
        fail("bad_png", str(exc))
        return issues

    viewport = entry.get("viewport")
    if isinstance(viewport, dict):
        ew, eh = viewport.get("width"), viewport.get("height")
        if ew and int(ew) != w:
            fail("viewport_width", f"IHDR width {w} != expected {ew}")
        if eh and int(eh) != h:
            fail("viewport_height", f"IHDR height {h} != expected {eh}")
    elif isinstance(viewport, str) and "x" in viewport.lower():
        parts = viewport.lower().replace("×", "x").split("x")
        if len(parts) == 2 and parts[0].strip().isdigit() and parts[1].strip().isdigit():
            ew, eh = int(parts[0].strip()), int(parts[1].strip())
            if ew != w:
                fail("viewport_width", f"IHDR width {w} != expected {ew}")
            if eh != h:
                fail("viewport_height", f"IHDR height {h} != expected {eh}")

    try:
        _, _, pixels = decode_png_rgb(data)
        std = luma_std(pixels)
    except ValueError as exc:
        fail("decode_png", str(exc))
        return issues

    if std < MIN_LUMA_STD:
        fail(
            "low_variance",
            f"near-uniform capture (luma std={std:.2f} < {MIN_LUMA_STD})",
        )

    digest = hashlib.sha256(data).hexdigest()
    key = f"{entry.get('site', '')}|{entry.get('viewport', '')}|{label}"
    hashes.setdefault(digest, []).append(key)

    url = entry.get("url")
    if isinstance(url, str) and url.startswith("data:"):
        fail("reset_page", "url starts with data: (reset / blank tab)")

    snippet = entry.get("bodyTextSnippet") or ""
    if isinstance(snippet, str):
        for marker in RESET_MARKERS:
            if marker in snippet:
                fail("reset_page", f"bodyTextSnippet contains reset marker: {marker!r}")
        for marker in VITE_ERROR_MARKERS:
            if marker in snippet:
                fail("error_page", f"bodyTextSnippet contains Vite error marker: {marker!r}")

    expected_port = entry.get("expectedPort")
    if expected_port is not None and url:
        got = url_port(url)
        if got != int(expected_port):
            fail(
                "wrong_port",
                f"url port {got} != expectedPort {expected_port}",
            )

    expected_title = entry.get("expectedTitleContains")
    title = entry.get("title")
    if expected_title:
        if not isinstance(title, str) or expected_title not in title:
            fail(
                "title_mismatch",
                f"title {title!r} missing expectedTitleContains {expected_title!r}",
            )

    # 3D-by-default: require non-zero canvasRect unless explicit 2D opt-out.
    # Directory-mode stubs (file/site/viewport only) skip the canvas gate.
    no3d = entry.get("no3d") is True
    file_only = not any(
        key in entry
        for key in (
            "url",
            "title",
            "expectCanvas",
            "canvasRect",
            "consoleErrors",
            "pageErrors",
            "expectedPort",
            "bodyTextSnippet",
            "no3d",
        )
    )
    if not no3d and not file_only:
        rect = entry.get("canvasRect")
        cw = rect.get("width") if isinstance(rect, dict) else None
        ch = rect.get("height") if isinstance(rect, dict) else None
        try:
            cw_f = float(cw) if cw is not None else 0.0
            ch_f = float(ch) if ch is not None else 0.0
        except (TypeError, ValueError):
            cw_f = ch_f = 0.0
        if cw_f <= 0 or ch_f <= 0:
            fail(
                "zero_canvas",
                f"3D capture requires non-zero canvasRect (got {rect!r}); "
                f'set "no3d": true only for explicit 2D / no-3D briefs',
            )

    # Optional: non-empty canvas pixel count (blank WebGL even when rect > 0).
    if entry.get("expectCanvas") is True and not no3d and "canvasNonEmptyPixels" in entry:
        raw_px = entry.get("canvasNonEmptyPixels")
        try:
            px = int(raw_px)
        except (TypeError, ValueError):
            fail(
                "empty_canvas_pixels",
                f"canvasNonEmptyPixels must be an int (got {raw_px!r})",
            )
        else:
            if px <= 0:
                fail(
                    "empty_canvas_pixels",
                    f"expectCanvas true but canvasNonEmptyPixels={px} (blank/occluded GL)",
                )

    # Optional: per-stage luma stds catch blank <View> stages under a busy page.
    if "stageLumaStds" in entry and entry.get("stageLumaStds") is not None:
        stages = entry.get("stageLumaStds")
        if not isinstance(stages, list):
            fail("blank_stage", "stageLumaStds must be a list")
        else:
            for i, item in enumerate(stages):
                if isinstance(item, dict):
                    name = item.get("name", i)
                    std_raw = item.get("std")
                else:
                    name = i
                    std_raw = item
                try:
                    std_f = float(std_raw)
                except (TypeError, ValueError):
                    fail(
                        "blank_stage",
                        f"stageLumaStds[{i}] std must be a number (got {std_raw!r})",
                    )
                    continue
                if std_f < MIN_STAGE_LUMA_STD:
                    fail(
                        "blank_stage",
                        f"stage {name!r} luma std={std_f:.2f} < {MIN_STAGE_LUMA_STD} "
                        f"(blank/occluded View)",
                    )

    for err_key, code in (("consoleErrors", "console_errors"), ("pageErrors", "page_errors")):
        errors = entry.get(err_key)
        if errors is None:
            continue
        if not isinstance(errors, list):
            fail(code, f"{err_key} must be a list")
        elif len(errors) > 0:
            fail(code, f"{err_key} not empty ({len(errors)})")

    return issues


def find_duplicates(hashes: dict[str, list[str]]) -> list[dict[str, Any]]:
    issues: list[dict[str, Any]] = []
    for digest, keys in hashes.items():
        if len(keys) < 2:
            continue
        # Flag when the same bytes appear under different site or viewport labels.
        sites = {k.split("|", 1)[0] for k in keys}
        viewports = {k.split("|")[1] if "|" in k else "" for k in keys}
        if len(sites) > 1 or len(viewports) > 1 or len(set(keys)) > 1:
            # Always flag identical PNG reused more than once across captures.
            issues.append(
                {
                    "file": keys[0],
                    "code": "duplicate_hash",
                    "message": (
                        f"identical PNG SHA-256 {digest[:16]}… reused across "
                        f"{len(keys)} captures: {keys}"
                    ),
                }
            )
    return issues


def write_png_rgb(path: Path, w: int, h: int, pixels: list[tuple[int, int, int]]) -> None:
    """Minimal 8-bit RGB PNG writer for --self-check fixtures."""
    raw = bytearray()
    for y in range(h):
        raw.append(0)  # filter None
        for x in range(w):
            r, g, b = pixels[y * w + x]
            raw.extend((r & 255, g & 255, b & 255))
    compressed = zlib.compress(bytes(raw), 9)

    def chunk(tag: bytes, payload: bytes) -> bytes:
        return (
            struct.pack(">I", len(payload))
            + tag
            + payload
            + struct.pack(">I", zlib.crc32(tag + payload) & 0xFFFFFFFF)
        )

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    path.write_bytes(PNG_SIG + chunk(b"IHDR", ihdr) + chunk(b"IDAT", compressed) + chunk(b"IEND", b""))


def solid_png(path: Path, w: int, h: int, rgb: tuple[int, int, int]) -> None:
    write_png_rgb(path, w, h, [rgb] * (w * h))


def noisy_png(path: Path, w: int, h: int, seed: int = 1) -> None:
    pixels = []
    state = seed & 0xFFFFFFFF
    for i in range(w * h):
        state = (1664525 * state + 1013904223) & 0xFFFFFFFF
        r = (state >> 16) & 255
        state = (1664525 * state + 1013904223) & 0xFFFFFFFF
        g = (state >> 16) & 255
        state = (1664525 * state + 1013904223) & 0xFFFFFFFF
        b = (state >> 16) & 255
        # Keep variance high: mix checker + noise
        if ((i // w) + (i % w)) % 2 == 0:
            pixels.append((r, g, b))
        else:
            pixels.append((255 - r, 255 - g, 255 - b))
    write_png_rgb(path, w, h, pixels)


def run_checks(entries: list[dict[str, Any]], base: Path) -> dict[str, Any]:
    hashes: dict[str, list[str]] = {}
    issues: list[dict[str, Any]] = []
    checked = 0
    for entry in entries:
        path = resolve_file(entry, base)
        issues.extend(check_capture(entry, path, hashes))
        checked += 1
    issues.extend(find_duplicates(hashes))
    passed = len(issues) == 0
    return {
        "ok": passed,
        "checked": checked,
        "issueCount": len(issues),
        "issues": issues,
    }


def self_check() -> int:
    failures: list[str] = []

    def expect_pass(label: str, result: dict[str, Any]) -> None:
        if not result["ok"]:
            failures.append(f"{label}: expected pass, got {result['issues']}")

    def expect_fail(label: str, result: dict[str, Any], code: str) -> None:
        codes = {i["code"] for i in result["issues"]}
        if result["ok"] or code not in codes:
            failures.append(f"{label}: expected fail code {code}, got {result}")

    with tempfile.TemporaryDirectory(prefix="verify_qa_") as tmp:
        root = Path(tmp)
        good = root / "good.png"
        blank = root / "blank.png"
        blank_white = root / "blank-white.png"
        missing = root / "missing.png"
        dup_a = root / "site-a" / "hero.png"
        dup_b = root / "site-b" / "hero.png"
        dup_a.parent.mkdir()
        dup_b.parent.mkdir()
        noisy_png(good, 64, 48, seed=7)
        solid_png(blank, 64, 48, (12, 12, 12))
        solid_png(blank_white, 64, 48, (255, 255, 255))
        noisy_png(dup_a, 32, 32, seed=99)
        # identical bytes across sites
        dup_b.write_bytes(dup_a.read_bytes())

        expect_pass(
            "high-variance-3d",
            run_checks(
                [
                    {
                        "file": "good.png",
                        "site": "demo",
                        "viewport": {"width": 64, "height": 48},
                        "url": "http://127.0.0.1:5173/",
                        "expectedPort": 5173,
                        "title": "Demo Site",
                        "expectedTitleContains": "Demo",
                        "expectCanvas": True,
                        "canvasRect": {"width": 640, "height": 400},
                        "bodyTextSnippet": "Welcome to the demo",
                        "consoleErrors": [],
                        "pageErrors": [],
                    }
                ],
                root,
            ),
        )

        expect_pass(
            "no3d-null-canvas",
            run_checks(
                [
                    {
                        "file": "good.png",
                        "site": "demo-2d",
                        "viewport": {"width": 64, "height": 48},
                        "url": "http://127.0.0.1:5173/",
                        "expectedPort": 5173,
                        "title": "2D Only",
                        "expectedTitleContains": "2D",
                        "no3d": True,
                        "canvasRect": None,
                        "bodyTextSnippet": "No WebGL on this page",
                        "consoleErrors": [],
                        "pageErrors": [],
                    }
                ],
                root,
            ),
        )

        expect_fail(
            "blank-black",
            run_checks([{"file": "blank.png", "site": "demo", "viewport": "64x48"}], root),
            "low_variance",
        )

        expect_fail(
            "blank-white",
            run_checks(
                [{"file": "blank-white.png", "site": "demo", "viewport": "64x48"}],
                root,
            ),
            "low_variance",
        )

        expect_fail(
            "missing-file",
            run_checks(
                [{"file": "missing.png", "site": "demo", "viewport": "64x48"}],
                root,
            ),
            "missing_file",
        )
        assert not missing.exists()

        expect_fail(
            "duplicate",
            run_checks(
                [
                    {"file": "site-a/hero.png", "site": "alpha", "viewport": "desktop"},
                    {"file": "site-b/hero.png", "site": "beta", "viewport": "desktop"},
                ],
                root,
            ),
            "duplicate_hash",
        )

        # Reset-tab text (use a valid high-variance PNG so only text gate fires)
        expect_fail(
            "reset-tab",
            run_checks(
                [
                    {
                        "file": "good.png",
                        "site": "demo",
                        "url": "http://127.0.0.1:5175/",
                        "expectedPort": 5175,
                        "bodyTextSnippet": "This hidden browser tab was reset by the host",
                        "canvasRect": {"width": 100, "height": 100},
                        "consoleErrors": [],
                    }
                ],
                root,
            ),
            "reset_page",
        )

        expect_fail(
            "wrong-port",
            run_checks(
                [
                    {
                        "file": "good.png",
                        "site": "demo",
                        "url": "http://127.0.0.1:5173/",
                        "expectedPort": 5175,
                        "canvasRect": {"width": 100, "height": 100},
                        "consoleErrors": [],
                    }
                ],
                root,
            ),
            "wrong_port",
        )

        expect_fail(
            "zero-canvas",
            run_checks(
                [
                    {
                        "file": "good.png",
                        "site": "demo",
                        "url": "http://127.0.0.1:5173/",
                        "expectedPort": 5173,
                        "canvasRect": {"width": 0, "height": 0},
                        "consoleErrors": [],
                    }
                ],
                root,
            ),
            "zero_canvas",
        )

        expect_fail(
            "null-canvas-without-no3d",
            run_checks(
                [
                    {
                        "file": "good.png",
                        "site": "demo",
                        "url": "http://127.0.0.1:5173/",
                        "expectedPort": 5173,
                        "canvasRect": None,
                        "consoleErrors": [],
                    }
                ],
                root,
            ),
            "zero_canvas",
        )

        expect_fail(
            "console-error",
            run_checks(
                [
                    {
                        "file": "good.png",
                        "site": "demo",
                        "url": "http://127.0.0.1:5173/",
                        "expectedPort": 5173,
                        "canvasRect": {"width": 100, "height": 100},
                        "consoleErrors": ["Uncaught TypeError: boom"],
                    }
                ],
                root,
            ),
            "console_errors",
        )

        expect_fail(
            "page-error",
            run_checks(
                [
                    {
                        "file": "good.png",
                        "site": "demo",
                        "url": "http://127.0.0.1:5173/",
                        "expectedPort": 5173,
                        "canvasRect": {"width": 100, "height": 100},
                        "pageErrors": ["Page crashed"],
                        "consoleErrors": [],
                    }
                ],
                root,
            ),
            "page_errors",
        )

        expect_fail(
            "empty-canvas-pixels",
            run_checks(
                [
                    {
                        "file": "good.png",
                        "site": "demo",
                        "url": "http://127.0.0.1:5173/",
                        "expectedPort": 5173,
                        "expectCanvas": True,
                        "canvasRect": {"width": 640, "height": 400},
                        "canvasNonEmptyPixels": 0,
                        "consoleErrors": [],
                    }
                ],
                root,
            ),
            "empty_canvas_pixels",
        )

        expect_fail(
            "blank-stage-luma",
            run_checks(
                [
                    {
                        "file": "good.png",
                        "site": "demo",
                        "url": "http://127.0.0.1:5173/",
                        "expectedPort": 5173,
                        "canvasRect": {"width": 640, "height": 400},
                        "stageLumaStds": [
                            {"name": "hero", "std": 12.0},
                            {"name": "feature-b", "std": 0.4},
                        ],
                        "consoleErrors": [],
                    }
                ],
                root,
            ),
            "blank_stage",
        )

        # data: url gate
        expect_fail(
            "data-url",
            run_checks(
                [
                    {
                        "file": "good.png",
                        "site": "demo",
                        "url": "data:text/html,reset",
                        "canvasRect": {"width": 100, "height": 100},
                        "consoleErrors": [],
                    }
                ],
                root,
            ),
            "reset_page",
        )

    if failures:
        print(json.dumps({"ok": False, "selfCheckFailures": failures}, indent=2))
        print(f"SELF-CHECK FAIL ({len(failures)})", file=sys.stderr)
        for item in failures:
            print(f"  - {item}", file=sys.stderr)
        return 1

    print(json.dumps({"ok": True, "selfCheck": "passed"}, indent=2))
    print("SELF-CHECK PASS")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate QA capture manifests / PNG directories (stdlib only).",
    )
    parser.add_argument(
        "manifest",
        nargs="?",
        help="QA manifest JSON (array or {captures:[...]}) or directory of PNGs",
    )
    parser.add_argument(
        "--self-check",
        action="store_true",
        help="build synthetic PNGs/manifests and verify every pass/fail gate",
    )
    args = parser.parse_args(argv)

    if args.self_check:
        return self_check()
    if not args.manifest:
        parser.error("manifest path required (or pass --self-check)")

    path = Path(args.manifest)
    entries = load_manifest(path)
    base = path if path.is_dir() else path.parent
    result = run_checks(entries, base)
    print(json.dumps(result, indent=2))
    if result["ok"]:
        print(f"QA GUARD PASS — {result['checked']} capture(s)")
        return 0
    print(
        f"QA GUARD FAIL — {result['issueCount']} issue(s) in {result['checked']} capture(s)",
        file=sys.stderr,
    )
    for issue in result["issues"]:
        print(f"  [{issue['code']}] {issue['file']}: {issue['message']}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
