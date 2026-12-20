#!/usr/bin/env python3
"""Shortlist resource-intel JSONL. Stdlib only.

Lightweight deterministic relevance order (not first-N file order).
Resolves registry via $AAYAMIKA_REGISTRY, then walk-up for
registries/resource-intel, then skill-local data/ (standalone portability).
Ignores process cwd. Prints a compact JSON array.
"""

import argparse
import io
import json
import os
import sys
from contextlib import redirect_stdout
from pathlib import Path

# ponytail: full scan + sort is fine while catalogs stay few-MB; index later if needed.
KNOWN = ("verified-reusable.jsonl", "pending.jsonl", "components.jsonl", "study-only.jsonl")
SOURCES = ("verified-reusable.jsonl", "pending.jsonl")
FALLBACK = (
    "Fallback: filter the JSONL you have by category, keywords, frameworks, and license; "
    "keep about 8 rows. Do not load whole catalogs into chat."
)
COPYLEFT_CLASSES = frozenset({"weak-copyleft", "strong-copyleft"})
COPYLEFT_PREFIXES = (
    "GPL-",
    "AGPL-",
    "LGPL-",
    "MPL-",
    "EPL-",
    "EUPL-",
    "CC-BY-SA-",
)
# Compact static groups so single-token / layman queries hit obvious aliases.
_SYNONYM_GROUPS = (
    ("perfume", "fragrance", "scent", "sillage"),
    ("car", "automotive", "vehicle"),
    ("fluid", "smoke", "liquid", "water"),
    ("particle", "nebula", "stars"),
    ("scroll", "parallax", "lenis"),
    # Layman brief expansions (overlap scoring — do not require every synonym).
    (
        "ecommerce",
        "e-commerce",
        "store",
        "product",
        "cart",
        "drawer",
        "carousel",
        "shop",
    ),
    ("edtech", "education", "interactive", "tabs", "accordion", "learning"),
    ("portfolio", "gallery", "scroll", "motion", "webgl", "showcase"),
    ("blog", "editorial", "typography", "markdown"),
    ("landing", "hero", "scroll-hero", "motion"),
    # Domain briefs from blind stress tests (map layman nouns → catalog tokens).
    ("coffee", "roastery", "cafe", "product", "shop", "store", "cart"),
    ("roastery", "coffee", "cafe", "product", "shop", "store"),
    ("architecture", "studio", "architect", "building", "webgl", "three"),
    ("devrel", "developer", "docs", "documentation", "code", "interactive"),
    ("polyhaven", "poly-haven", "hdri", "gltf", "glb", "cc0"),
    ("hdri", "polyhaven", "environment", "hdr"),
)
SYNONYMS = {
    word: tuple(other for other in group if other != word)
    for group in _SYNONYM_GROUPS
    for word in group
}
# Hinglish / filler tokens that must not zero out multi-word layman queries.
STOPWORDS = frozenset(
    {
        "a",
        "an",
        "and",
        "app",
        "apps",
        "around",
        "bana",
        "banao",
        "build",
        "create",
        "for",
        "in",
        "ka",
        "ke",
        "ki",
        "like",
        "make",
        "of",
        "on",
        "or",
        "page",
        "pages",
        "please",
        "se",
        "site",
        "sites",
        "the",
        "to",
        "using",
        "want",
        "website",
        "websites",
        "with",
        "color",
        "colour",
        "colors",
        "colours",
    }
)


def die(msg: str) -> None:
    print(msg, file=sys.stderr)
    raise SystemExit(1)


def is_registry(path: Path) -> bool:
    return path.is_dir() and any((path / name).is_file() for name in KNOWN)


def find_registry() -> Path:
    script = Path(__file__).resolve()
    skill_root = script.parents[1]
    env = os.environ.get("AAYAMIKA_REGISTRY", "").strip()
    if env:
        cand = Path(env).expanduser().resolve()
        if is_registry(cand):
            return cand
        die(
            f"AAYAMIKA_REGISTRY={env} is not a resource-intel directory "
            f"(need one of: {', '.join(KNOWN)}).\n{FALLBACK}"
        )
    # Prefer full repo registries/resource-intel when present (walk-up).
    for parent in script.parents:
        cand = parent / "registries" / "resource-intel"
        if is_registry(cand):
            return cand
    # Standalone skill copy: lean Tier 1+2 catalog under data/.
    data = skill_root / "data"
    if is_registry(data):
        return data
    die(
        "resource-intel registry not found. Walked up from "
        f"{script} for registries/resource-intel, then checked {data}. "
        "AAYAMIKA_REGISTRY is unset.\n"
        "In-repo: keep registries/resource-intel. Standalone: ship data/ next to "
        f"scripts/, or set AAYAMIKA_REGISTRY.\n{FALLBACK}"
    )


def as_list(value) -> list:
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    return list(value)


def words(query: str) -> list:
    """Split on whitespace/punctuation but keep hyphenated compounds (scroll-hero)."""
    out, cur = [], []
    for ch in query.casefold():
        if ch.isalnum() or ch == "-":
            cur.append(ch)
        elif cur:
            tok = "".join(cur).strip("-")
            if len(tok) >= 2:
                out.append(tok)
            cur = []
    if cur:
        tok = "".join(cur).strip("-")
        if len(tok) >= 2:
            out.append(tok)
    return out


def content_words(query: str) -> list:
    """Alphanumeric tokens with layman/Hinglish stopwords removed."""
    toks = [w for w in words(query) if w not in STOPWORDS]
    return toks or words(query)


def blob(rec: dict) -> str:
    parts = [
        str(rec.get("id") or ""),
        str(rec.get("name") or ""),
        str(rec.get("componentRole") or ""),
        str(rec.get("notes") or ""),
    ]
    for key in ("categories", "keywords", "useCases"):
        parts.extend(str(item) for item in as_list(rec.get(key)))
    return " ".join(parts).casefold()


def has_token(values, needle: str) -> bool:
    want = needle.casefold()
    return any(str(item).casefold() == want for item in as_list(values))


def token_in_text(token: str, text: str, *, use_synonyms: bool = True) -> bool:
    if token in text:
        return True
    if not use_synonyms:
        return False
    return any(syn in text for syn in SYNONYMS.get(token, ()))


def is_copyleft(rec: dict) -> bool:
    klass = str(rec.get("licenseClass") or "").casefold()
    if klass in COPYLEFT_CLASSES:
        return True
    lic = str(rec.get("license") or "").upper()
    return any(lic.startswith(prefix) for prefix in COPYLEFT_PREFIXES)


def matches(rec: dict, filt: dict) -> bool:
    status = filt.get("status") or "verified"
    if status != "all":
        if str(rec.get("verificationStatus") or "").casefold() != status:
            return False
    if not filt.get("allow_copyleft") and is_copyleft(rec):
        return False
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
    text = blob(rec)
    # --role: exact componentRole (or literal token hit). No layman synonyms —
    # those would map scroll-hero → hero and false-positive whole engines.
    if filt.get("role"):
        want = filt["role"].casefold().strip()
        role = str(rec.get("componentRole") or "").casefold()
        tokens = content_words(filt["role"])
        if role == want:
            pass
        elif tokens and all(
            token_in_text(token, text, use_synonyms=False) for token in tokens
        ):
            pass
        else:
            return False
    # --keyword: token overlap + synonyms so layman multi-word briefs still hit.
    if filt.get("keyword"):
        tokens = content_words(filt["keyword"])
        if not tokens or not any(token_in_text(token, text) for token in tokens):
            return False
    return True


def is_component(rec: dict) -> bool:
    return bool(rec.get("parentSourceId")) or bool(rec.get("componentRole"))


def _int_or(value, default: int) -> int:
    if value is None or value == "":
        return default
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def relevance(rec: dict, filt: dict) -> tuple:
    """Deterministic quality order: verified, tier, stars, lexical, id."""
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
        score += 8 * sum(1 for t in role_tokens if token_in_text(t, role))
    kw = filt.get("keyword")
    if kw:
        name_id = f"{rec.get('id') or ''} {rec.get('name') or ''}".casefold()
        text = blob(rec)
        toks = content_words(kw)
        hit = sum(1 for t in toks if token_in_text(t, text))
        # Overlap fraction rewards multi-token queries without requiring AND.
        if toks:
            score += int(20 * hit / len(toks))
        score += 6 * sum(1 for t in toks if token_in_text(t, name_id))
        score += 2 * hit
    if filt.get("category") and has_token(rec.get("categories"), filt["category"]):
        score += 10
    verified = str(rec.get("verificationStatus") or "").casefold() == "verified"
    if verified:
        score += 5
    # ascending: verified first, lower qualityTier, higher stars, stronger lexical, id
    return (
        0 if verified else 1,
        _int_or(rec.get("qualityTier"), 2),
        -_int_or(rec.get("stars"), 0),
        -score,
        str(rec.get("id") or ""),
    )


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
    for key in ("licenseClass", "qualityTier"):
        if rec.get(key) is not None:
            out[key] = rec[key]
    return out


def files_for(kind: str, role: str | None, include_study: bool) -> tuple:
    # When searching by component role, read components before whole-library sources.
    names = []
    prefer_components = bool(role) and kind in ("components", "both")
    if prefer_components or kind == "components":
        names.append("components.jsonl")
    if kind in ("sources", "both"):
        names.extend(SOURCES)
    if kind == "both" and not prefer_components:
        names.append("components.jsonl")
    if include_study:
        names.append("study-only.jsonl")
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
    paths = [
        reg / name
        for name in files_for(kind, filt.get("role"), bool(filt.get("include_study")))
        if (reg / name).is_file()
    ]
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
    has_pending = (reg / "pending.jsonl").is_file()
    has_study = (reg / "study-only.jsonl").is_file()
    has_components = (reg / "components.jsonl").is_file()
    # Full repo has pending/study; standalone data/ ships verified-reusable + components.
    has_full = has_pending and has_study and has_components
    base = {"status": "verified", "allow_copyleft": False, "include_study": False}
    queries = [
        (
            "r3f-scroll-mit",
            {**base, "category": "scroll-3d", "framework": "r3f", "license": "MIT", "kind": "both"},
        ),
        (
            "three-particles",
            {
                **base,
                "category": "particles",
                "keyword": "particle",
                "framework": "three",
                "kind": "sources",
            },
        ),
    ]
    if has_components:
        queries.append(
            (
                "scroll-hero-role",
                {**base, "role": "scroll-hero", "kind": "both", "status": "verified"},
            )
        )
    else:
        print("skip: scroll-hero-role (no components.jsonl)")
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
            if filt.get("status") == "verified":
                assert hit.get("verificationStatus") == "verified"
        assert hits, label

    verified_only, _, _ = search(
        reg, "both", {**base, "status": "verified", "keyword": "three"}, 8
    )
    assert verified_only and all(h.get("verificationStatus") == "verified" for h in verified_only)

    if has_pending:
        # --status verified excludes pending
        pending_only, _, _ = search(
            reg, "both", {**base, "status": "pending", "keyword": "three"}, 8
        )
        assert pending_only and all(
            h.get("verificationStatus") == "pending" for h in pending_only
        )
    else:
        print("skip: pending status filter (no pending.jsonl)")

    if has_full:
        # copyleft excluded by default; included with --allow-copyleft
        no_copy, _, _ = search(
            reg, "sources", {**base, "license": "GPL-3.0", "keyword": "shader"}, 8
        )
        assert not no_copy, no_copy
        with_copy, _, _ = search(
            reg,
            "sources",
            {**base, "allow_copyleft": True, "license": "GPL-3.0", "keyword": "shader"},
            8,
        )
        assert with_copy and all(
            str(h.get("license") or "").upper().startswith("GPL-") for h in with_copy
        )
    else:
        print("skip: copyleft allow/deny (slim permissive catalog)")

    if has_study:
        without_study, _, _ = search(
            reg, "sources", {**base, "status": "all", "keyword": "active-theory"}, 5
        )
        with_study, _, _ = search(
            reg,
            "sources",
            {**base, "status": "all", "include_study": True, "keyword": "active-theory"},
            5,
        )
        assert not without_study
        assert with_study and any(h.get("id") == "active-theory" for h in with_study)
    else:
        print("skip: --include-study (no study-only.jsonl)")

    # synonym match (notes + alias map)
    assert matches(
        {
            "id": "x",
            "notes": "luxury fragrance bottle hero",
            "verificationStatus": "verified",
            "license": "MIT",
        },
        {**base, "keyword": "perfume"},
    )
    syn_hits, _, _ = search(
        reg, "sources", {**base, "keyword": "nebula", "framework": "three"}, 5
    )
    # "nebula" ↔ "particle" / "stars"; at least one particle-ish verified three source
    assert syn_hits or matches(
        {
            "id": "y",
            "keywords": ["particle"],
            "verificationStatus": "verified",
            "license": "MIT",
        },
        {**base, "keyword": "nebula"},
    )

    # deterministic quality ranking (verified → tier → stars → lexical → id)
    a = {
        "id": "b-pending",
        "name": "scroll",
        "verificationStatus": "pending",
        "qualityTier": 1,
        "stars": 9999,
        "license": "MIT",
        "keywords": ["scroll"],
    }
    b = {
        "id": "a-verified-low-stars",
        "name": "scroll",
        "verificationStatus": "verified",
        "qualityTier": 2,
        "stars": 1,
        "license": "MIT",
        "keywords": ["scroll"],
    }
    c = {
        "id": "c-verified-high-stars",
        "name": "scroll",
        "verificationStatus": "verified",
        "qualityTier": 2,
        "stars": 500,
        "license": "MIT",
        "keywords": ["scroll"],
    }
    d = {
        "id": "d-verified-tier1",
        "name": "scroll",
        "verificationStatus": "verified",
        "qualityTier": 1,
        "stars": 10,
        "license": "MIT",
        "keywords": ["scroll"],
    }
    ranked = sorted([a, b, c, d], key=lambda rec: relevance(rec, {**base, "keyword": "scroll"}))
    assert [r["id"] for r in ranked] == [
        "d-verified-tier1",
        "c-verified-high-stars",
        "a-verified-low-stars",
        "b-pending",
    ], [r["id"] for r in ranked]

    if has_components:
        comps, _, _ = search(
            reg, "components", {**base, "status": "verified", "category": "scroll-3d"}, 8
        )
        assert comps and all(hit.get("parentSourceId") for hit in comps)
        assert all(h.get("verificationStatus") == "verified" for h in comps)
        # --role returns verified item-level components (full-repo and standalone data/)
        role_hits, _, _ = search(
            reg, "both", {**base, "status": "verified", "role": "scroll-hero"}, 5
        )
        assert role_hits, "scroll-hero verified"
        assert all(h.get("verificationStatus") == "verified" for h in role_hits)
        assert role_hits[0].get("componentRole") == "scroll-hero" or role_hits[0].get(
            "parentSourceId"
        ), role_hits[0]
        buf_role = io.StringIO()
        with redirect_stdout(buf_role):
            assert main(["--role", "scroll-hero", "--limit", "5"]) == 0
        cli_role = json.loads(buf_role.getvalue())
        assert cli_role and all(
            h.get("verificationStatus") == "verified" for h in cli_role
        ), "--role CLI verified"
        print("ok: --role returns verified components")
    else:
        print("skip: components / --role (no components.jsonl)")

    # --query is an alias for --keyword
    buf = io.StringIO()
    with redirect_stdout(buf):
        assert main(["--query", "three", "--limit", "1"]) == 0
    query_hits = json.loads(buf.getvalue())
    assert query_hits and isinstance(query_hits, list), "--query alias"
    print("ok: --query aliases --keyword")

    # Multi-word + layman overlap (must not AND-fail to zero hits)
    multi_queries = (
        "3d product viewer",
        "ecommerce cart drawer",
        "scroll animation",
        "red green",
        "ecommerce website banao",
        "red green ecommerce",
        "ai coding startup",
        "3d motion portfolio",
        # Blind stress-test domain briefs (Batch 1 + Batch 2)
        "ecommerce product 3d",
        "red and green color ka ecommerce website banao",
        "ai developer code 3d",
        "3d portfolio showcase",
        "poly haven gltf hdri",
        "blog editorial typography",
        "coffee roastery",
        "architecture studio",
        "devrel developer",
    )
    for q in multi_queries:
        buf = io.StringIO()
        with redirect_stdout(buf):
            assert main(["--query", q, "--limit", "5"]) == 0, q
        hits = json.loads(buf.getvalue())
        assert isinstance(hits, list) and hits, f"multi-word empty: {q!r}"
        assert all(h.get("verificationStatus") == "verified" for h in hits), q
    print("ok: multi-word / layman / stress-test domain queries")

    # Unknown query → empty list, no traceback
    buf = io.StringIO()
    with redirect_stdout(buf):
        assert main(["--query", "zzzzqwerty-no-such-resource-xyz", "--limit", "5"]) == 0
    assert json.loads(buf.getvalue()) == []
    print("ok: unknown query returns []")

    # Empty filter must fail cleanly via argparse (no traceback)
    try:
        main([])
        raise AssertionError("expected SystemExit for empty filters")
    except SystemExit as exc:
        assert exc.code not in (0, None)
    print("ok: empty filters exit non-zero without traceback")

    # --role drawer (UI) and --role scroll-hero
    if has_components:
        for role in ("drawer", "scroll-hero"):
            buf = io.StringIO()
            with redirect_stdout(buf):
                assert main(["--role", role, "--limit", "5"]) == 0, role
            role_hits = json.loads(buf.getvalue())
            assert role_hits and all(
                h.get("verificationStatus") == "verified" for h in role_hits
            ), role
        print("ok: --role drawer + scroll-hero")

    # --allow-copyleft / --include-study CLI smoke (when catalogs exist)
    if has_full:
        buf = io.StringIO()
        with redirect_stdout(buf):
            assert (
                main(
                    [
                        "--keyword",
                        "shader",
                        "--license",
                        "GPL-3.0",
                        "--allow-copyleft",
                        "--limit",
                        "3",
                        "--kind",
                        "sources",
                    ]
                )
                == 0
            )
        assert json.loads(buf.getvalue())
        print("ok: --allow-copyleft CLI")
    if has_study:
        buf = io.StringIO()
        with redirect_stdout(buf):
            assert (
                main(
                    [
                        "--keyword",
                        "active-theory",
                        "--status",
                        "all",
                        "--include-study",
                        "--limit",
                        "3",
                        "--kind",
                        "sources",
                    ]
                )
                == 0
            )
        assert any(h.get("id") == "active-theory" for h in json.loads(buf.getvalue()))
        print("ok: --include-study CLI")

    print("self-check ok")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Shortlist resource-intel JSONL with deterministic relevance order.",
        epilog="Pass --self-check to print shortlist sizes against full catalog bytes.",
    )
    parser.add_argument("--category")
    parser.add_argument(
        "--keyword",
        "--query",
        dest="keyword",
        help="tokens matched in id, name, notes, categories, keywords (--query is an alias)",
    )
    parser.add_argument(
        "--role",
        help="component role; prefers item-level components over whole libraries",
    )
    parser.add_argument("--framework", help="exact frameworks[] or keywords[] token")
    parser.add_argument("--license", help="exact license string, case-insensitive")
    parser.add_argument(
        "--status",
        choices=("verified", "pending", "all"),
        default="verified",
        help="verificationStatus filter (default: verified)",
    )
    parser.add_argument(
        "--allow-copyleft",
        action="store_true",
        help="include strong/weak copyleft and share-alike licenses (excluded by default)",
    )
    parser.add_argument(
        "--include-study",
        action="store_true",
        help="also search study-only.jsonl",
    )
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
        "status": args.status,
        "allow_copyleft": args.allow_copyleft,
        "include_study": args.include_study,
    }
    if not any(filt[k] for k in ("category", "keyword", "role", "framework", "license")):
        parser.error(
            "pass at least one filter: --category --keyword/--query --role --framework --license"
        )
    hits, _, _ = search(find_registry(), args.kind, filt, args.limit)
    print(emit(hits))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
