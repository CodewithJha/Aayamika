#!/usr/bin/env python3
"""Fetch commercial immersive / product-showcase pages. studyOnly records only."""

import html
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed

UA = "AayamikaResearch/1.0"
CHECKED = "2026-12-15"
OUT = "/Users/priyanshujha/Projects/Aayamika/registries/resource-intel/_staging/study-immersive.jsonl"

BAD_TITLE = re.compile(
    r"just a moment|access denied|attention required|403 forbidden|not found|"
    r"page not found|error \d|captcha|cloudflare|robot check|enable javascript and cookies|"
    r"sorry, you have been blocked|request blocked|bad gateway|service unavailable",
    re.I,
)
SKIP_HOSTS = {
    "github.com", "gitlab.com", "bitbucket.org", "npmjs.com", "npmjs.org",
    "youtube.com", "youtu.be", "twitter.com", "x.com", "facebook.com",
    "instagram.com", "linkedin.com", "tiktok.com", "pinterest.com", "reddit.com",
    "wikipedia.org", "medium.com", "codepen.io", "codesandbox.io", "glitch.com",
    "stackoverflow.com", "unpkg.com", "jsdelivr.net", "cdnjs.com", "gstatic.com",
    "googleapis.com", "schema.org", "w3.org", "duckduckgo.com", "google.com",
    "web.archive.org", "archive.org", "t.co", "goo.gl", "bit.ly", "fonts.google.com",
}
# OSS project sites — not commercial study references
OSS_HOSTS = {
    "threejs.org", "p5js.org", "babylonjs.com", "aframe.io", "pixijs.com",
    "playcanvas.com", "cesium.com", "deck.gl", "webglfundamentals.org",
    "developer.mozilla.org", "khronos.org", "github.io",
}

# url, expect token, discovery class
SEEDS = [
    ("https://lusion.co/", "lusion", "studio-portfolio"),
    ("https://activetheory.net/", "active", "studio-portfolio"),
    ("https://www.resn.co.nz/", "resn", "studio-portfolio"),
    ("https://bruno-simon.com/", "bruno", "studio-portfolio"),
    ("https://www.instrument.com/", "instrument", "studio-portfolio"),
    ("https://locomotive.ca/", "locomotive", "studio-portfolio"),
    ("https://www.14islands.com/", "14", "studio-portfolio"),
    ("https://basement.studio/", "basement", "studio-portfolio"),
    ("https://makemepulse.com/", "pulse", "studio-portfolio"),
    ("https://www.basicagency.com/", "basic", "studio-portfolio"),
    ("https://www.akqa.com/", "akqa", "studio-portfolio"),
    ("https://garden-eight.com/", "garden", "studio-portfolio"),
    ("https://www.unseen.co/", "unseen", "studio-portfolio"),
    ("https://igloo.inc/", "igloo", "studio-portfolio"),
    ("https://www.fantasy.co/", "fantasy", "studio-portfolio"),
    ("https://buck.co/", "buck", "studio-portfolio"),
    ("https://www.buck.co/", "buck", "studio-portfolio"),
    ("https://ustwo.com/", "ustwo", "studio-portfolio"),
    ("https://www.northkingdom.com/", "north", "studio-portfolio"),
    ("https://www.stinkstudios.com/", "stink", "studio-portfolio"),
    ("https://www.unit9.com/", "unit9", "studio-portfolio"),
    ("https://nexusstudios.com/", "nexus", "studio-portfolio"),
    ("https://preloaded.com/", "preloaded", "studio-portfolio"),
    ("https://www.media.monks.com/", "monks", "studio-portfolio"),
    ("https://www.rga.com/", "rga", "studio-portfolio"),
    ("https://www.hugeinc.com/", "huge", "studio-portfolio"),
    ("https://www.giantant.ca/", "giant", "studio-portfolio"),
    ("https://hellomonday.com/", "monday", "studio-portfolio"),
    ("https://www.darkroom.engineering/", "darkroom", "studio-portfolio"),
    ("https://www.samsy.ninja/", "samsy", "studio-portfolio"),
    ("https://aristidebenoist.com/", "aristide", "studio-portfolio"),
    ("https://www.immersive-garden.com/", "immersive", "studio-portfolio"),
    ("https://immersive-g.com/", "immersive", "studio-portfolio"),
    ("https://akella.me/", "akella", "studio-portfolio"),
    ("https://www.maximeheckel.com/", "heckel", "studio-portfolio"),
    ("https://www.olivierlarose.com/", "olivier", "studio-portfolio"),
    ("https://www.awwwards.com/websites/webgl/", "awwwards", "catalog"),
    ("https://www.cssdesignawards.com/", "css", "catalog"),
    ("https://thefwa.com/", "fwa", "catalog"),
    ("https://godly.website/", "godly", "catalog"),
    ("https://www.siteinspire.com/", "siteinspire", "catalog"),
    ("https://www.shadertoy.com/", "shadertoy", "creative-coding"),
    ("https://threejs-journey.com/", "journey", "studio-portfolio"),
    ("https://www.teamlab.art/", "teamlab", "immersive-storytelling"),
    ("https://refikanadol.com/", "refik", "immersive-storytelling"),
    ("https://www.momentfactory.com/", "moment", "studio-portfolio"),
    ("https://www.jam3.com/", "jam3", "studio-portfolio"),
    ("https://sidlee.com/", "sid", "studio-portfolio"),
    ("https://www.apple.com/apple-vision-pro/", "apple", "product-showcase"),
    ("https://www.apple.com/shop/buy-mac/macbook-pro/", "apple", "product-configurator"),
    ("https://www.apple.com/airpods-pro/", "apple", "product-showcase"),
    ("https://www.nike.com/nike-by-you", "nike", "product-configurator"),
    ("https://www.tesla.com/model3/design", "tesla", "product-configurator"),
    ("https://www.porsche.com/", "porsche", "product-configurator"),
    ("https://www.bmwusa.com/", "bmw", "product-configurator"),
    ("https://www.bmw.com/", "bmw", "product-showcase"),
    ("https://www.mercedes-benz.com/", "mercedes", "product-configurator"),
    ("https://www.audi.com/", "audi", "product-showcase"),
    ("https://www.ferrari.com/", "ferrari", "product-showcase"),
    ("https://www.lamborghini.com/", "lamborghini", "product-showcase"),
    ("https://www.bugatti.com/", "bugatti", "product-showcase"),
    ("https://www.astonmartin.com/", "aston", "product-showcase"),
    ("https://www.rolls-roycemotorcars.com/", "rolls", "product-showcase"),
    ("https://www.bentley.com/", "bentley", "product-showcase"),
    ("https://www.mclaren.com/", "mclaren", "product-showcase"),
    ("https://www.polestar.com/", "polestar", "product-configurator"),
    ("https://www.rivian.com/", "rivian", "product-configurator"),
    ("https://www.lucidmotors.com/", "lucid", "product-configurator"),
    ("https://www.volvocars.com/", "volvo", "product-showcase"),
    ("https://www.mini.com/", "mini", "product-showcase"),
    ("https://www.genesis.com/", "genesis", "product-showcase"),
    ("https://www.cadillac.com/", "cadillac", "product-showcase"),
    ("https://www.ikea.com/us/en/planners/pax-planner/", "ikea", "product-configurator"),
    ("https://www.ikea.com/us/en/planners/kitchen-planner/", "ikea", "product-configurator"),
    ("https://www.hermanmiller.com/resources/3d-models-and-planning-tools/product-configurators/", "herman", "product-configurator"),
    ("https://www.usm.com/en/office/configurator-sales/", "usm", "product-configurator"),
    ("https://www.carlhansen.com/en/en/inspiration/configurator", "hansen", "product-configurator"),
    ("https://www.vitra.com/en-us/", "vitra", "product-showcase"),
    ("https://www.hay.com/", "hay", "product-showcase"),
    ("https://www.muuto.com/", "muuto", "product-showcase"),
    ("https://www.flos.com/", "flos", "product-showcase"),
    ("https://www.knoll.com/", "knoll", "product-showcase"),
    ("https://www.louispoulsen.com/", "poulsen", "product-showcase"),
    ("https://www.bang-olufsen.com/", "bang", "product-showcase"),
    ("https://www.dior.com/", "dior", "product-showcase"),
    ("https://www.chanel.com/", "chanel", "product-showcase"),
    ("https://www.gucci.com/", "gucci", "product-showcase"),
    ("https://www.prada.com/", "prada", "product-showcase"),
    ("https://www.louisvuitton.com/", "vuitton", "product-showcase"),
    ("https://www.balenciaga.com/", "balenciaga", "product-showcase"),
    ("https://www.bottegaveneta.com/", "bottega", "product-showcase"),
    ("https://www.hermes.com/", "herm", "product-showcase"),
    ("https://www.cartier.com/", "cartier", "product-showcase"),
    ("https://www.rolex.com/", "rolex", "product-showcase"),
    ("https://www.patek.com/", "patek", "product-showcase"),
    ("https://www.audemarspiguet.com/", "audemars", "product-showcase"),
    ("https://www.ray-ban.com/", "ray-ban", "product-showcase"),
    ("https://www.warbyparker.com/", "warby", "product-showcase"),
    ("https://www.oakley.com/", "oakley", "product-showcase"),
    ("https://www.dyson.com/", "dyson", "product-showcase"),
    ("https://www.bose.com/", "bose", "product-showcase"),
    ("https://www.sonos.com/", "sonos", "product-showcase"),
    ("https://www.samsung.com/us/", "samsung", "product-showcase"),
    ("https://www.meta.com/quest/", "meta", "product-showcase"),
    ("https://www.playstation.com/", "play", "product-showcase"),
    ("https://www.xbox.com/", "xbox", "product-showcase"),
    ("https://www.nintendo.com/", "nintendo", "product-showcase"),
    ("https://www.dji.com/", "dji", "product-showcase"),
    ("https://www.lego.com/", "lego", "product-showcase"),
    ("https://www.specialized.com/", "specialized", "product-configurator"),
    ("https://www.trekbikes.com/", "trek", "product-showcase"),
    ("https://www.rimowa.com/", "rimowa", "product-showcase"),
    ("https://www.aesop.com/", "aesop", "product-showcase"),
    ("https://www.newbalance.com/", "balance", "product-showcase"),
    ("https://www.adidas.com/", "adidas", "product-showcase"),
    ("https://www.puma.com/", "puma", "product-showcase"),
    ("https://www.burberry.com/", "burberry", "product-showcase"),
    ("https://www.moncler.com/", "moncler", "product-showcase"),
    ("https://www.armani.com/", "armani", "product-showcase"),
    ("https://www.zegna.com/", "zegna", "product-showcase"),
    ("https://www.sbs.com.au/theboat/", "boat", "immersive-storytelling"),
    ("https://www.nytimes.com/projects/2012/snow-fall/index.html", "snow", "immersive-storytelling"),
    ("https://pinepoint.nfb.ca/", "pine", "immersive-storytelling"),
    ("https://bear71.nfb.ca/", "bear", "immersive-storytelling"),
    ("https://www.nfb.ca/interactive/", "nfb", "immersive-storytelling"),
    ("https://highrise.nfb.ca/", "highrise", "immersive-storytelling"),
    ("https://pudding.cool/", "pudding", "immersive-storytelling"),
    ("https://pitchinteractive.com/", "pitch", "immersive-storytelling"),
    ("https://ig.ft.com/", "financial", "immersive-storytelling"),
    ("https://www.reuters.com/graphics/", "reuters", "immersive-storytelling"),
    ("https://www.nationalgeographic.com/", "national", "immersive-storytelling"),
]

DDG = [
    "https://html.duckduckgo.com/html/?q=awwwards+best+webgl+websites",
    "https://html.duckduckgo.com/html/?q=immersive+webgl+storytelling+documentary+site",
    "https://html.duckduckgo.com/html/?q=3d+product+configurator+brand+website",
    "https://html.duckduckgo.com/html/?q=site+of+the+day+webgl+awwwards+2025+2026",
]
DIRECTORIES = [
    "https://www.awwwards.com/websites/webgl/",
    "https://godly.website/",
    "https://www.siteinspire.com/",
    "https://thefwa.com/",
    "https://www.cssdesignawards.com/",
]


def host_of(url):
    try:
        host = urllib.parse.urlparse(url).netloc.lower()
    except Exception:
        return ""
    if host.startswith("www."):
        host = host[4:]
    return host.split(":")[0]


def clean_url(url):
    url = html.unescape(url).strip().rstrip(").,;\"'")
    if url.startswith("//"):
        url = "https:" + url
    if not url.startswith("http"):
        return None
    parts = urllib.parse.urlsplit(url)
    if parts.scheme not in ("http", "https"):
        return None
    path = parts.path or "/"
    if re.search(r"\.(png|jpe?g|gif|svg|webp|css|js|pdf|zip|mp4|woff2?)($|\?)", path, re.I):
        return None
    return urllib.parse.urlunsplit((parts.scheme, parts.netloc, path, "", ""))


def blob(text):
    return " ".join((text or "").split())


def fetch(url, limit=350_000):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml",
        "Accept-Language": "en",
    })
    try:
        with urllib.request.urlopen(req, timeout=18) as r:
            raw = r.read(limit)
            return r.status, r.geturl(), raw, dict(r.headers)
    except urllib.error.HTTPError as e:
        raw = e.read(40_000) if e.fp else b""
        return e.code, url, raw, dict(e.headers or {})
    except Exception as e:
        return 0, url, b"", {"error": type(e).__name__}


def decode(raw, headers):
    charset = "utf-8"
    ctype = headers.get("Content-Type") or headers.get("content-type") or ""
    m = re.search(r"charset=([\w.-]+)", ctype, re.I)
    if m:
        charset = m.group(1)
    try:
        return raw.decode(charset, "replace")
    except LookupError:
        return raw.decode("utf-8", "replace")


def title_of(text):
    m = re.search(r"<title[^>]*>(.*?)</title>", text, re.I | re.S)
    if m:
        t = blob(re.sub(r"<[^>]+>", " ", m.group(1)))
        if t:
            return html.unescape(t)[:180]
    m = re.search(r'<meta[^>]+property=["\']og:title["\'][^>]+content=["\']([^"\']+)', text, re.I)
    if not m:
        m = re.search(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:title["\']', text, re.I)
    if m:
        return html.unescape(blob(m.group(1)))[:180]
    return ""


def copyright_snip(text):
    plain = re.sub(r"<script[\s\S]*?</script>", " ", text, flags=re.I)
    plain = re.sub(r"<style[\s\S]*?</style>", " ", plain, flags=re.I)
    plain = re.sub(r"<[^>]+>", " ", plain)
    plain = html.unescape(blob(plain))
    m = re.search(
        r".{0,60}(?:©|\(c\)|copyright|all rights reserved).{0,90}",
        plain,
        re.I,
    )
    if m:
        return blob(m.group(0))[:180]
    return ""


def legal_href(text, base):
    m = re.search(
        r'href=["\']([^"\']*(?:/terms|/legal|/imprint|/copyright|conditions-of-use)[^"\']*)["\']',
        text,
        re.I,
    )
    if not m:
        return None
    return urllib.parse.urljoin(base, html.unescape(m.group(1)))


def extract_links(text):
    found = []
    for m in re.finditer(r"https?://[^\s\"'<>\\]+", text):
        cu = clean_url(m.group(0))
        if cu:
            found.append(cu)
    # duckduckgo redirect
    for m in re.finditer(r"uddg=([^&\"']+)", text):
        cu = clean_url(urllib.parse.unquote(m.group(1)))
        if cu:
            found.append(cu)
    return found


def skip_host(host):
    if not host or "." not in host:
        return True
    if host in SKIP_HOSTS or host in OSS_HOSTS:
        return True
    for s in SKIP_HOSTS:
        if host.endswith("." + s):
            return True
    return False


def make_id(name, used):
    base = re.sub(r"[^a-z0-9]+", "-", (name or "site").lower()).strip("-")[:64] or "site"
    i = "study-" + base
    n = 2
    while i in used:
        i = f"study-{base}-{n}"
        n += 1
    used.add(i)
    return i


def categories_for(text, url, seed_cat, expect_ok):
    blob_l = (text + " " + url).lower()
    cats = []

    def add(c, ok):
        if ok and c not in cats:
            cats.append(c)

    add("product-configurator", bool(re.search(r"configurat|customi[sz]e your|build your|design your|personalize|by you|planner", blob_l)))
    add("immersive-storytelling", bool(re.search(r"documentary|scrolly|interactive story|storytelling|the boat|snow fall", blob_l)) or (expect_ok and seed_cat == "immersive-storytelling"))
    add("studio-portfolio", expect_ok and seed_cat == "studio-portfolio")
    add("product-showcase", expect_ok and seed_cat in ("product-showcase", "product-configurator") or bool(re.search(r"\bwebgl\b|three\.js|product", blob_l)))
    add("catalog", seed_cat == "catalog" and expect_ok)
    add("creative-coding", seed_cat == "creative-coding" and expect_ok)
    if "product-showcase" in cats and "product-configurator" in cats:
        pass
    if not cats and expect_ok and seed_cat:
        cats.append(seed_cat if seed_cat != "product-configurator" else "product-showcase")
    if not cats:
        cats.append("commercial-reference")
    # de-dupe showcase if it's only the word product on every commerce page — keep it, it's the class
    return cats[:4]


def record_from_fetch(url, status, final, text, seed_cat, expect, discovery, used):
    if status != 200:
        return None
    title = title_of(text)
    if not title or BAD_TITLE.search(title):
        return None
    final_clean = clean_url(final) or final
    host = host_of(final_clean)
    if skip_host(host):
        return None
    expect_ok = True
    if expect:
        hay = (title + " " + final_clean).lower()
        if expect.lower() not in hay and expect.lower() not in text.lower()[:8000]:
            return None
    copy = copyright_snip(text)
    evidence_url = final_clean
    if not copy:
        legal = legal_href(text, final_clean)
        if legal and host_of(legal) == host:
            st2, fin2, raw2, hdr2 = fetch(legal, limit=200_000)
            if st2 == 200:
                t2 = decode(raw2, hdr2)
                copy = copyright_snip(t2)
                if copy:
                    evidence_url = clean_url(fin2) or legal
    verified = bool(copy)
    frameworks = []
    low = text.lower()
    if "three.min.js" in low or "three.module.js" in low or "/three@" in low or "three.js" in low:
        frameworks.append("three")
    if "babylon.js" in low or "babylonjs" in low:
        frameworks.append("babylon")
    if "aframe" in low:
        frameworks.append("aframe")
    keywords = []
    for w in ("webgl", "webgpu", "configurator", "storytelling", "immersive"):
        if w in low and w not in keywords:
            keywords.append(w)
    notes = f"Study-only commercial or editorial reference. Do not copy layout, copy, marks, or assets. Fetched title: {title}."
    if copy:
        notes += f" Proprietary notice: {copy}"
    else:
        notes += " No copyright or all-rights sentence in the fetched HTML, so the license is not marked verified."
    if seed_cat and seed_cat not in ("catalog",):
        if seed_cat == "product-configurator" and "product-configurator" not in categories_for(text, final_clean, seed_cat, True):
            notes += " Configurator UI was not visible in the initial HTML."
    if "shadertoy" in host:
        notes += " Shadertoy sketches are individually licensed; the site itself is not a reusable code grant."
    cats = categories_for(text, final_clean, seed_cat, expect_ok)
    return {
        "schemaVersion": 1,
        "id": make_id(title or host, used),
        "verificationStatus": "verified" if verified else "pending",
        "studyOnly": True,
        "name": title[:120],
        "canonicalUrl": final_clean,
        "categories": cats,
        "discoveryUrls": [discovery],
        "previewUrl": final_clean,
        "sourceCodeUrl": None,
        "frameworks": frameworks,
        "license": "LicenseRef-Proprietary" if verified else None,
        "licenseEvidenceUrl": evidence_url if verified else None,
        "freeOrPaid": "unknown",
        "installMethod": "link",
        "keywords": keywords[:8],
        "checkedAt": CHECKED,
        "notes": notes[:800],
        "evidence": [{
            "claim": (
                f"Fetched {CHECKED} with UA {UA}. HTTP {status}. Title: {title}."
                + (f" Notice: {copy}" if copy else " No copyright sentence in the response.")
            )[:400],
            "url": evidence_url,
        }],
        "_host": host,
        "_seed": bool(seed_cat),
        "_verified": verified,
    }


def mine_directories():
    extra = []  # (url, discovery)
    pages = []
    targets = list(DDG) + list(DIRECTORIES)
    print(f"directory fetches {len(targets)}", flush=True)
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(fetch, u, 400_000): u for u in targets}
        for fut in as_completed(futs):
            src = futs[fut]
            status, final, raw, hdr = fut.result()
            text = decode(raw, hdr) if raw else ""
            print(f"dir {status} bytes={len(raw)} {src[:70]}", flush=True)
            if status != 200 or not text:
                continue
            pages.append((src, text))
    # second hop: article pages from DDG only, limited
    articles = []
    for src, text in pages:
        if "duckduckgo" not in src:
            for u in extract_links(text):
                h = host_of(u)
                if skip_host(h):
                    continue
                extra.append((u, src))
            continue
        links = extract_links(text)
        for u in links:
            h = host_of(u)
            if skip_host(h):
                continue
            if any(k in u.lower() for k in ("awwwards", "webgl", "configurator", "immersive", "story")) or "duckduckgo" not in src:
                articles.append(u)
    articles = articles[:24]
    print(f"second-hop articles {len(articles)}", flush=True)
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(fetch, u, 300_000): u for u in articles}
        for fut in as_completed(futs):
            src = futs[fut]
            status, final, raw, hdr = fut.result()
            if status != 200 or not raw:
                continue
            text = decode(raw, hdr)
            for u in extract_links(text):
                h = host_of(u)
                if skip_host(h):
                    continue
                extra.append((u, src))
    # one URL per host from mined set, prefer configurator-ish paths
    by_host = defaultdict(list)
    for u, src in extra:
        by_host[host_of(u)].append((u, src))
    chosen = []
    for h, lst in by_host.items():
        def rank(pair):
            u, _ = pair
            path = urllib.parse.urlparse(u).path.lower()
            bonus = 0
            if re.search(r"config|build|planner|webgl|story|immers", path):
                bonus -= 5
            return (bonus, len(path))
        lst.sort(key=rank)
        chosen.append(lst[0])
    print(f"mined hosts {len(chosen)}", flush=True)
    return chosen[:80]


def main():
    mined = mine_directories()
    jobs = []
    seen_url = set()
    for url, expect, cat in SEEDS:
        cu = clean_url(url)
        if not cu or cu in seen_url:
            continue
        seen_url.add(cu)
        jobs.append((cu, expect, cat, cu))
    for url, src in mined:
        cu = clean_url(url)
        if not cu or cu in seen_url:
            continue
        # don't duplicate seed hosts more than the seeds already cover
        if host_of(cu) in {host_of(s[0]) for s in SEEDS}:
            continue
        seen_url.add(cu)
        jobs.append((cu, None, None, src))
    print(f"fetching {len(jobs)} study urls", flush=True)
    used = set()
    rows = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {}
        for url, expect, cat, discovery in jobs:
            futs[ex.submit(fetch, url)] = (url, expect, cat, discovery)
        done = 0
        for fut in as_completed(futs):
            url, expect, cat, discovery = futs[fut]
            status, final, raw, hdr = fut.result()
            done += 1
            text = decode(raw, hdr) if raw else ""
            rec = record_from_fetch(url, status, final, text, cat, expect, discovery, used) if text or status == 200 else None
            if rec:
                rows.append(rec)
            if done % 30 == 0:
                print(f"study {done}/{len(jobs)} kept {len(rows)}", flush=True)
    # cap 3 per host, prefer verified then seeds
    rows.sort(key=lambda r: (not r["_verified"], not r["_seed"]))
    host_n = defaultdict(int)
    final = []
    seen_canon = set()
    for rec in rows:
        if host_n[rec["_host"]] >= 3:
            continue
        key = rec["canonicalUrl"].rstrip("/").lower()
        if key in seen_canon:
            continue
        seen_canon.add(key)
        host_n[rec["_host"]] += 1
        assert rec["studyOnly"] is True
        final.append({k: v for k, v in rec.items() if not k.startswith("_")})
    final.sort(key=lambda r: (r["verificationStatus"] != "verified", r["name"].lower()))
    with open(OUT, "w", encoding="utf-8") as f:
        for row in final:
            f.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
    v = sum(1 for r in final if r["verificationStatus"] == "verified")
    p = sum(1 for r in final if r["verificationStatus"] == "pending")
    print(json.dumps({"written": len(final), "verified": v, "pending": p, "out": OUT}, indent=2), flush=True)


if __name__ == "__main__":
    main()
