#!/usr/bin/env python3
"""Shortlist resource-intel JSONL. Stdlib only. No ranking.

Resolves the registry from this file (walk up for registries/resource-intel,
including one vendored inside the skill install), then $AAYAMIKA_REGISTRY.
Does not use the process cwd. Prints a compact JSON array.
"""

import argparse
import json
import os
import sys
from pathlib import Path

# ponytail: linear scan, stop at --limit. An index is only worth it if catalogs leave the few-MB range.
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
    for parent in script.parents:
        cand = parent / "registries" / "resource-intel"
        if is_registry(cand):
            return cand
    env = os.environ.get("AAYAMIKA_REGISTRY", "").strip()
    if env:
        cand = Path(env).expanduser()
        if is_registry(cand):
            return cand
        die(
            f"AAYAMIKA_REGISTRY={env} is not a resource-intel directory "
            f"(need one of: {', '.join(KNOWN)}).\n{FALLBACK}"
        )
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


def files_for(kind: str) -> tuple:
    names = []
    if kind in ("sources", "both"):
        names.extend(SOURCES)
    if kind in ("components", "both"):
        names.append("components.jsonl")
    return tuple(names)


def search(reg: Path, kind: str, filt: dict, limit: int):
    """Return (hits, bytes_scanned, catalog_bytes). Stops reading once limit is met."""
    hits = []
    scanned = 0
    paths = [reg / name for name in files_for(kind) if (reg / name).is_file()]
    catalog = sum(path.stat().st_size for path in paths)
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
                if isinstance(rec, dict) and matches(rec, filt):
                    hits.append(compact(rec))
                    if len(hits) >= limit:
                        return hits, scanned, catalog
    return hits, scanned, catalog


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
    print("self-check ok")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Shortlist resource-intel JSONL (no ranking).",
        epilog="Pass --self-check to print shortlist sizes against full catalog bytes.",
    )
    parser.add_argument("--category")
    parser.add_argument("--keyword", help="tokens matched in id, name, categories, keywords")
    parser.add_argument(
        "--role",
        help="component role; matches componentRole plus id/name/categories/keywords/useCases",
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
