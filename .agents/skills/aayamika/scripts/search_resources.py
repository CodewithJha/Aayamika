#!/usr/bin/env python3
"""Shortlist resource-intel JSONL. Stdlib only.

Lightweight deterministic relevance order (not first-N file order).
Resolves registry via $AAYAMIKA_REGISTRY, then walk-up from this file for
registries/resource-intel (skill-vendored copy counts). Ignores process cwd.
Prints a compact JSON array.
"""

import argparse
import json
import os
import sys
from pathlib import Path

# ponytail: full scan + sort is fine while catalogs stay few-MB; index later if needed.
KNOWN = ("verified-reusable.jsonl", "pending.jsonl", "components.jsonl")
SOURCES = ("verified-reusable.jsonl", "pending.jsonl")
FALLBACK = (
    "Fallback: filter the JSONL you have by category, keywords, frameworks, and license; "
    "keep about 8 rows. Do not load whole catalogs into chat."
)


def die(msg: str) -> None:
    print(msg, file=sys.stderr)
    raise SystemExit(1)


def is_registry(path: Path) -> bool:
    return path.is_dir() and any((path / name).is_file() for name in KNOWN)


def find_registry() -> Path:
    script = Path(__file__).resolve()
    env = os.environ.get("AAYAMIKA_REGISTRY", "").strip()
    if env:
        cand = Path(env).expanduser().resolve()
        if is_registry(cand):
            return cand
        die(
            f"AAYAMIKA_REGISTRY={env} is not a resource-intel directory "
            f"(need one of: {', '.join(KNOWN)}).\n{FALLBACK}"
        )
    for parent in script.parents:
        cand = parent / "registries" / "resource-intel"
        if is_registry(cand):
            return cand
    die(
        "resource-intel registry not found. Walked up from "
        f"{script} for registries/resource-intel. AAYAMIKA_REGISTRY is unset.\n"
        "A portable install can place registries/resource-intel inside the skill directory, "
        f"or set AAYAMIKA_REGISTRY.\n{FALLBACK}"
    )


def as_list(value) -> list:
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    return list(value)


def words(query: str) -> list:
    out, cur = [], []
    for ch in query.casefold():
        if ch.isalnum():
            cur.append(ch)
        elif cur:
            out.append("".join(cur))
            cur = []
    if cur:
        out.append("".join(cur))
    return [w for w in out if len(w) >= 2]


def blob(rec: dict) -> str:
    parts = [
        str(rec.get("id") or ""),
        str(rec.get("name") or ""),
        str(rec.get("componentRole") or ""),
    ]
    for key in ("categories", "keywords", "useCases"):
        parts.extend(str(item) for item in as_list(rec.get(key)))
    return " ".join(parts).casefold()


def has_token(values, needle: str) -> bool:
    want = needle.casefold()
    return any(str(item).casefold() == want for item in as_list(values))


def matches(rec: dict, filt: dict) -> bool:
    if filt.get("category") and not has_token(rec.get("categories"), filt["category"]):
        return False
    if filt.get("framework"):
        # r3f is often only a keyword, not a frameworks[] entry.
        if not (
            has_token(rec.get("frameworks"), filt["framework"])
            or has_token(rec.get("keywords"), filt["framework"])
        ):
            return False
    if filt.get("license"):
        if str(rec.get("license") or "").casefold() != filt["license"].casefold():
            return False
    for key in ("keyword", "role"):
        if not filt.get(key):
            continue
        tokens = words(filt[key])
        if not tokens or not all(token in blob(rec) for token in tokens):
            return False
    return True


def is_component(rec: dict) -> bool:
    return bool(rec.get("parentSourceId")) or bool(rec.get("componentRole"))


def relevance(rec: dict, filt: dict) -> tuple:
    """Higher score first; stable id tiebreak. Not a ranking engine — lexical fit only."""
    score = 0
    role_q = (filt.get("role") or "").casefold().strip()
    role = str(rec.get("componentRole") or "").casefold()
    if role_q:
        if role == role_q:
            score += 100
        elif role_q and role_q in role:
            score += 40
        if is_component(rec):
            score += 50  # prefer item-level components over whole libraries for --role
        role_tokens = words(filt["role"])
        score += 8 * sum(1 for t in role_tokens if t in role)
    kw = filt.get("keyword")
    if kw:
        name_id = f"{rec.get('id') or ''} {rec.get('name') or ''}".casefold()
        score += 6 * sum(1 for t in words(kw) if t in name_id)
        score += 2 * sum(1 for t in words(kw) if t in blob(rec))
    if filt.get("category") and has_token(rec.get("categories"), filt["category"]):
        score += 10
    if str(rec.get("verificationStatus") or "").casefold() == "verified":
        score += 5
    # sort key: (-score, id) so callers can sort ascending on this tuple via reverse patterns
    return (-score, str(rec.get("id") or ""))


def compact(rec: dict) -> dict:
    out = {
        "id": rec.get("id"),
        "name": rec.get("name"),
        "canonicalUrl": rec.get("canonicalUrl"),
        "license": rec.get("license"),
        "categories": as_list(rec.get("categories")),
        "frameworks": as_list(rec.get("frameworks")),
        "verificationStatus": rec.get("verificationStatus"),
    }
    parent = rec.get("parentSourceId")
    if parent:
        out["parentSourceId"] = parent
    role = rec.get("componentRole")
    if role:
        out["componentRole"] = role
    return out


def files_for(kind: str, role: str | None) -> tuple:
    # When searching by component role, read components before whole-library sources.
    names = []
    prefer_components = bool(role) and kind in ("components", "both")
    if prefer_components or kind == "components":
        names.append("components.jsonl")
    if kind in ("sources", "both"):
        names.extend(SOURCES)
    if kind == "both" and not prefer_components:
        names.append("components.jsonl")
    # de-dupe while preserving order
    seen, ordered = set(), []
    for name in names:
        if name not in seen:
            seen.add(name)
            ordered.append(name)
    return tuple(ordered)


def search(reg: Path, kind: str, filt: dict, limit: int):
    """Return (hits, bytes_scanned, catalog_bytes). Scores all matches, returns top --limit."""
    hits = []
    scanned = 0
    paths = [reg / name for name in files_for(kind, filt.get("role")) if (reg / name).is_file()]
    catalog = sum(path.stat().st_size for path in paths)
    seen_ids = set()
    for path in paths:
        with path.open("rb") as handle:
            for line in handle:
                scanned += len(line)
                if not line.strip():
                    continue
                try:
                    rec = json.loads(line)
                except (json.JSONDecodeError, UnicodeDecodeError):
                    continue
                if not isinstance(rec, dict) or not matches(rec, filt):
                    continue
                rid = rec.get("id")
                if rid in seen_ids:
                    continue
                if rid is not None:
                    seen_ids.add(rid)
                hits.append(rec)
    hits.sort(key=lambda rec: relevance(rec, filt))
    return [compact(rec) for rec in hits[:limit]], scanned, catalog


def emit(hits: list) -> str:
    return json.dumps(hits, ensure_ascii=False, separators=(",", ":"))


def self_check() -> int:
    reg = find_registry()
    queries = (
        (
            "r3f-scroll-mit",
            {"category": "scroll-3d", "framework": "r3f", "license": "MIT", "kind": "both"},
        ),
        (
            "three-particles",
            {"category": "particles", "keyword": "particle", "framework": "three", "kind": "sources"},
        ),
        (
            "scroll-hero-role",
            {"role": "scroll-hero", "kind": "both"},
        ),
    )
    print(f"registry={reg}")
    for label, filt in queries:
        kind = filt.get("kind", "both")
        hits, scanned, catalog = search(reg, kind, filt, 8)
        body = emit(hits)
        print(
            f"{label}: shortlist={len(hits)} shortlist_bytes={len(body.encode())} "
            f"scanned_bytes={scanned} catalog_bytes={catalog} "
            f"~tok_short={len(body.encode()) // 4} ~tok_catalog={catalog // 4}"
        )
        assert len(hits) <= 8
        for hit in hits:
            if filt.get("category"):
                assert has_token(hit["categories"], filt["category"])
            if filt.get("license"):
                assert str(hit["license"] or "").casefold() == filt["license"].casefold()
        assert hits, label
    comps, _, _ = search(reg, "components", {"category": "scroll-3d"}, 8)
    assert comps and all(hit.get("parentSourceId") for hit in comps)
    # --role must surface item-level components ahead of whole-library sources
    role_hits, _, _ = search(reg, "both", {"role": "scroll-hero"}, 5)
    assert role_hits, "scroll-hero"
    assert role_hits[0].get("componentRole") == "scroll-hero" or role_hits[0].get(
        "parentSourceId"
    ), role_hits[0]
    print("self-check ok")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Shortlist resource-intel JSONL with deterministic relevance order.",
        epilog="Pass --self-check to print shortlist sizes against full catalog bytes.",
    )
    parser.add_argument("--category")
    parser.add_argument("--keyword", help="tokens matched in id, name, categories, keywords")
    parser.add_argument(
        "--role",
        help="component role; prefers item-level components over whole libraries",
    )
    parser.add_argument("--framework", help="exact frameworks[] or keywords[] token")
    parser.add_argument("--license", help="exact license string, case-insensitive")
    parser.add_argument("--limit", type=int, default=8)
    parser.add_argument("--kind", choices=("sources", "components", "both"), default="both")
    parser.add_argument("--self-check", action="store_true")
    args = parser.parse_args(argv)
    if args.self_check:
        return self_check()
    if args.limit < 1:
        parser.error("--limit must be >= 1")
    filt = {
        "category": args.category,
        "keyword": args.keyword,
        "role": args.role,
        "framework": args.framework,
        "license": args.license,
    }
    if not any(filt.values()):
        parser.error("pass at least one filter: --category --keyword --role --framework --license")
    hits, _, _ = search(find_registry(), args.kind, filt, args.limit)
    print(emit(hits))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
