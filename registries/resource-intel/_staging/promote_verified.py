#!/usr/bin/env python3
"""Fix id collisions, then promote pending→verified via GitHub license API only.

Does not invent licenses. Target ~1000 verified if honest evidence allows.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CHECKED = "2026-12-15"
TARGET_VERIFIED = 1000
WORKERS = 8

PERMISSIVE = {
    "MIT",
    "Apache-2.0",
    "BSD-2-Clause",
    "BSD-3-Clause",
    "BSD-3-Clause-Clear",
    "BSD-1-Clause",
    "ISC",
    "0BSD",
    "Unlicense",
    "Zlib",
    "CC0-1.0",
    "MIT-0",
    "BSL-1.0",
    "MPL-2.0",
    "LGPL-2.1",
    "LGPL-2.1-only",
    "LGPL-2.1-or-later",
    "LGPL-3.0",
    "LGPL-3.0-only",
    "LGPL-3.0-or-later",
    "BlueOak-1.0.0",
    "WTFPL",
    "CC-BY-4.0",
    "CC-BY-SA-4.0",
}
COPYLEFT = {
    "GPL-2.0",
    "GPL-2.0-only",
    "GPL-2.0-or-later",
    "GPL-3.0",
    "GPL-3.0-only",
    "GPL-3.0-or-later",
    "AGPL-3.0",
    "AGPL-3.0-only",
    "AGPL-3.0-or-later",
}
ACCEPT = PERMISSIVE | COPYLEFT
GH_RE = re.compile(r"^https?://github\.com/([^/]+)/([^/#?]+)", re.I)
PRIO = {
    "scroll-3d",
    "particles",
    "hero-background",
    "shaders",
    "glb-models",
    "immersive",
    "webgl-component",
    "3d-ui",
    "creative-vfx",
    "postprocessing",
}


def load(name: str) -> list[dict]:
    path = ROOT / name
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def dump(name: str, rows: list[dict]) -> None:
    (ROOT / name).write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows)
    )


def norm_url(url: str | None) -> str | None:
    if not url:
        return None
    return url.rstrip("/").lower().replace("https://www.", "https://").replace("http://www.", "http://")


def github_slug(url: str | None) -> str | None:
    if not url:
        return None
    match = GH_RE.match(url.strip())
    if not match:
        return None
    owner, repo = match.group(1), match.group(2)
    if repo.endswith(".git"):
        repo = repo[:-4]
    return f"{owner}/{repo}"


def fix_collisions(pending: list[dict], verified: list[dict]) -> tuple[list[dict], dict]:
    """Return cleaned pending + stats. Never deletes verified rows."""
    v_ids = {row["id"] for row in verified}
    v_urls = {norm_url(row.get("canonicalUrl")) for row in verified}
    stats = {"removed_dup_url": 0, "renamed": 0, "kept": 0}
    out: list[dict] = []
    seen_ids: set[str] = set(v_ids)
    rename = {
        # first spline-runtime row is the design site; npm row keeps spline-runtime
    }

    for row in pending:
        url = norm_url(row.get("canonicalUrl"))
        rid = row["id"]

        # Drop pending rows that duplicate an already-verified canonical URL family.
        if rid == "copperlicht" and rid in v_ids:
            stats["removed_dup_url"] += 1
            continue
        if rid == "nasa-3d-resources" and rid in v_ids:
            # different host than verified NASA page; keep but rename id
            row = dict(row)
            row["id"] = "nasa-3d-arc"
            rid = row["id"]
            stats["renamed"] += 1
        if rid == "gsap" and rid in v_ids:
            row = dict(row)
            row["id"] = "gsap-github"
            rid = row["id"]
            stats["renamed"] += 1

        # spline-runtime collision: design site vs npm runtime
        if rid == "spline-runtime":
            if "spline.design" in (row.get("canonicalUrl") or ""):
                row = dict(row)
                row["id"] = "spline-design"
                rid = row["id"]
                stats["renamed"] += 1
            elif seen_ids.intersection({"spline-runtime"}):
                # second occurrence of same id after rename of first — keep npm id
                pass

        if url and url in v_urls:
            stats["removed_dup_url"] += 1
            continue
        if rid in seen_ids:
            # last-resort unique id
            base = rid
            n = 2
            while f"{base}-{n}" in seen_ids:
                n += 1
            row = dict(row)
            row["id"] = f"{base}-{n}"
            rid = row["id"]
            stats["renamed"] += 1

        seen_ids.add(rid)
        if url:
            v_urls.add(url)  # prevent pending-pending URL dups later in loop
        out.append(row)
        stats["kept"] += 1
    return out, stats


def priority_score(row: dict) -> tuple:
    cats = set(row.get("categories") or [])
    stars = int(row.get("stargazersCount") or 0)
    prio = len(cats & PRIO)
    return (-prio, -stars, row.get("id") or "")


def fetch_license(full: str) -> dict:
    """Return {ok, spdx, evidence, quote, status, error}."""
    try:
        proc = subprocess.run(
            ["gh", "api", f"repos/{full}/license"],
            capture_output=True,
            text=True,
            timeout=60,
        )
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc), "full": full}
    if proc.returncode != 0:
        err = (proc.stderr or proc.stdout or "").strip()[:200]
        return {"ok": False, "status": proc.returncode, "error": err, "full": full}
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        return {"ok": False, "error": "bad-json", "full": full}
    lic = data.get("license") or {}
    spdx = lic.get("spdx_id")
    if spdx in (None, "NOASSERTION", "NONE"):
        return {"ok": False, "spdx": spdx, "error": "no-spdx", "full": full, "data": data}
    path = data.get("path") or "LICENSE"
    download = data.get("download_url") or f"https://github.com/{full}/blob/HEAD/{path}"
    # decode a short head for evidence quote when present
    quote = ""
    content_b64 = data.get("content")
    if content_b64:
        import base64

        try:
            raw = base64.b64decode(content_b64).decode("utf-8", errors="replace")
            quote = " ".join(raw.split())[:180]
        except Exception:  # noqa: BLE001
            quote = ""
    return {
        "ok": True,
        "spdx": spdx,
        "path": path,
        "evidence": download,
        "quote": quote,
        "html_url": data.get("html_url"),
        "full": full,
    }


def promote(row: dict, lic: dict) -> dict:
    spdx = lic["spdx"]
    out = dict(row)
    out["verificationStatus"] = "verified"
    out["studyOnly"] = False
    out["license"] = spdx
    out["licenseEvidenceUrl"] = lic["evidence"]
    out["freeOrPaid"] = out.get("freeOrPaid") if out.get("freeOrPaid") not in (None, "unknown") else "free"
    out["checkedAt"] = CHECKED
    claim = (
        f"GitHub license API for {lic['full']}: status=verified spdx={spdx} "
        f"path={lic.get('path')} head={lic.get('quote') or '(no body preview)'}"
    )
    evidence = list(out.get("evidence") or [])
    evidence.append({"claim": claim, "url": lic["evidence"]})
    out["evidence"] = evidence
    note = (out.get("notes") or "").strip()
    extra = f"Promoted {CHECKED} after GitHub license API SPDX={spdx}."
    if spdx in COPYLEFT:
        extra += f" {spdx} is copyleft; keep obligations on integration."
    out["notes"] = (note + " | " + extra).strip(" |")
    out.pop("githubLicenseKey", None)
    return out


def main() -> int:
    verified = load("verified-reusable.jsonl")
    pending = load("pending.jsonl")
    rejected = load("rejected.jsonl")

    pending, fix_stats = fix_collisions(pending, verified)
    print(json.dumps({"fix_collisions": fix_stats}, indent=2), flush=True)

    v_ids = {row["id"] for row in verified}
    v_urls = {norm_url(row.get("canonicalUrl")) for row in verified}
    need = max(0, TARGET_VERIFIED - len(verified))
    print(f"verified={len(verified)} pending={len(pending)} need≈{need} for target {TARGET_VERIFIED}", flush=True)

    candidates = []
    for row in pending:
        if row["id"] in v_ids:
            continue
        if norm_url(row.get("canonicalUrl")) in v_urls:
            continue
        slug = github_slug(row.get("canonicalUrl") or "") or github_slug(row.get("sourceCodeUrl") or "")
        if not slug:
            continue
        # skip clearly non-reusable claims without wasting API
        if (row.get("license") or "").lower() in {"proprietary", "item-level", "mixed"}:
            continue
        candidates.append((row, slug))

    candidates.sort(key=lambda pair: priority_score(pair[0]))
    # Fetch a bit more than need to absorb failures / non-accept SPDX
    fetch_n = min(len(candidates), max(need + 80, need * 2 if need else 0, 120))
    pool = candidates[:fetch_n]
    print(f"license-checking {len(pool)} / {len(candidates)} github candidates", flush=True)

    results: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(fetch_license, slug): slug for _, slug in pool}
        done = 0
        for fut in as_completed(futs):
            slug = futs[fut]
            results[slug] = fut.result()
            done += 1
            if done % 25 == 0 or done == len(pool):
                print(f"licensed {done}/{len(pool)}", flush=True)

    promoted_ids: set[str] = set()
    still_pending: list[dict] = []
    newly_verified: list[dict] = []
    newly_rejected: list[dict] = []
    fail_reasons: dict[str, int] = {}

    # Map slug -> first candidate row order
    by_slug_rows: dict[str, list[dict]] = {}
    pending_by_id = {row["id"]: row for row in pending}
    for row, slug in candidates:
        by_slug_rows.setdefault(slug, []).append(row)

    checked_ids = {row["id"] for row, _ in pool}

    for row, slug in pool:
        if len(verified) + len(newly_verified) >= TARGET_VERIFIED:
            # stop promoting once target hit; leave remainder pending
            if row["id"] not in promoted_ids:
                still_pending.append(row)
            continue
        lic = results.get(slug) or {"ok": False, "error": "missing"}
        if not lic.get("ok"):
            reason = lic.get("error") or "fetch-fail"
            fail_reasons[reason] = fail_reasons.get(reason, 0) + 1
            still_pending.append(row)
            continue
        spdx = lic["spdx"]
        if spdx not in ACCEPT:
            fail_reasons[f"spdx:{spdx}"] = fail_reasons.get(f"spdx:{spdx}", 0) + 1
            # honest reject for non-reusable SPDX when API returned a clear non-accept id
            if spdx in {"NOASSERTION", "NONE", None}:
                still_pending.append(row)
            else:
                rej = dict(row)
                rej["verificationStatus"] = "rejected"
                rej["license"] = spdx
                rej["licenseEvidenceUrl"] = lic.get("evidence")
                rej["checkedAt"] = CHECKED
                rej["notes"] = (
                    (rej.get("notes") or "")
                    + f" | Rejected {CHECKED}: GitHub SPDX={spdx} not in reusable accept set."
                ).strip(" |")
                evidence = list(rej.get("evidence") or [])
                evidence.append(
                    {
                        "claim": f"GitHub license API SPDX={spdx} outside reusable accept set.",
                        "url": lic.get("evidence"),
                    }
                )
                rej["evidence"] = evidence
                newly_rejected.append(rej)
            continue
        promoted = promote(row, lic)
        newly_verified.append(promoted)
        promoted_ids.add(row["id"])
        v_ids.add(row["id"])
        v_urls.add(norm_url(row.get("canonicalUrl")))

    for row in pending:
        if row["id"] in checked_ids or row["id"] in promoted_ids:
            continue
        still_pending.append(row)

    # Deduplicate still_pending by id (pool leftovers already appended)
    seen = set()
    deduped = []
    for row in still_pending:
        if row["id"] in promoted_ids or row["id"] in seen:
            continue
        # also drop if newly rejected
        if any(r["id"] == row["id"] for r in newly_rejected):
            continue
        seen.add(row["id"])
        deduped.append(row)
    still_pending = deduped

    verified_out = verified + newly_verified
    rejected_out = rejected + newly_rejected

    dump("verified-reusable.jsonl", verified_out)
    dump("pending.jsonl", still_pending)
    dump("rejected.jsonl", rejected_out)

    summary = {
        "verified": len(verified_out),
        "pending": len(still_pending),
        "rejected": len(rejected_out),
        "promoted": len(newly_verified),
        "new_rejected": len(newly_rejected),
        "fix_collisions": fix_stats,
        "fail_reasons_top": sorted(fail_reasons.items(), key=lambda x: -x[1])[:12],
        "target": TARGET_VERIFIED,
        "hit_target": len(verified_out) >= TARGET_VERIFIED,
    }
    print(json.dumps(summary, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
