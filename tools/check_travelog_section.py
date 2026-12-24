#!/usr/bin/env python3
"""Fail the build unless /travelog/ is the 遊記 index and every travel post lives under it.

Site rule (2026-12-24, CEO): the sidebar entry 「遊記」 opens /travelog/, a list of all
travel posts. Each post is its own page bundle at content/travelog/<slug>/index.md and is
served at /travelog/<slug>/. Older URLs must keep working as redirects.

Checks, against a built ./public:
  1. public/travelog/index.html exists and its <title> contains 遊記.
  2. Every content/travelog/<slug>/index.md is built at /travelog/<slug>/ and linked
     from /travelog/.
  3. No travel post is left under content/blog/ (directory names ending in -travelog).
  4. Every URL in LEGACY_URLS is built as a redirect to its new /travelog/<slug>/ page.
  5. No trip photos sit loose in content/travelog/ (e.g. fulong_01.jpg) without a post:
     a trip's photos belong in its bundle. Sets still waiting for a post are listed in
     PENDING_PHOTO_SETS with the reason.

Usage: python3 tools/check_travelog_section.py [public_dir]
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"

# Old public URLs (YouTube descriptions, earlier shares) -> where they must land now.
LEGACY_URLS = {
    "/blog/2026-11-14-jiantanshan-travelog/": "/travelog/2026-11-14-jiantanshan/",
    "/blog/2026-10-31-neihu-tcbd-travelog/": "/travelog/2026-10-31-neihu-tcbd/",
    "/blog/shanjia-travelog/": "/travelog/2026-10-27-shanjia/",
    "/travelog/shanjia/": "/travelog/2026-10-27-shanjia/",
}

# Loose photo sets in content/travelog/ that have no post yet, and why.
PENDING_PHOTO_SETS = {
    "yangmingshan": "photos only, no video or notes yet (found 2026-12-24); not asked to publish",
}

IMAGE_EXT = {".jpg", ".jpeg", ".png", ".webp"}


def read(public: Path, url: str):
    page = public / url.strip("/") / "index.html"
    return page.read_text(encoding="utf-8") if page.is_file() else None


def title_of(doc: str) -> str:
    m = re.search(r"<title>(.*?)</title>", doc, re.S)
    return html.unescape(m.group(1)).strip() if m else ""


def main(argv):
    public = Path(argv[1]) if len(argv) > 1 else ROOT / "public"
    errors = []

    index = read(public, "/travelog/")
    if index is None:
        errors.append("/travelog/ not built")
        index = ""
    elif "遊記" not in title_of(index):
        errors.append(f"/travelog/ title {title_of(index)!r} lacks '遊記' (not the 遊記 index)")

    slugs = sorted(p.parent.name for p in (CONTENT / "travelog").glob("*/index.md"))
    if not slugs:
        errors.append("no travel post bundles under content/travelog/<slug>/")
    for slug in slugs:
        url = f"/travelog/{slug}/"
        if read(public, url) is None:
            errors.append(f"{url} not built")
        if f'href="{url}"' not in index and f"href={url}" not in index \
                and f'href="https://ckw19810413.github.io{url}"' not in index \
                and f"href=https://ckw19810413.github.io{url}" not in index:
            errors.append(f"/travelog/ does not link to {url}")

    stray = sorted(p.name for p in (CONTENT / "blog").glob("*-travelog") if p.is_dir())
    for name in stray:
        errors.append(f"travel post still under content/blog/{name}/ (move it to content/travelog/)")

    for old, new in LEGACY_URLS.items():
        doc = read(public, old)
        if doc is None:
            errors.append(f"legacy URL {old} not built (add it to aliases of {new})")
        elif new not in doc or "http-equiv" not in doc.lower():
            errors.append(f"legacy URL {old} is not a redirect to {new}")

    loose = {}
    for p in (CONTENT / "travelog").iterdir():
        if p.is_file() and p.suffix.lower() in IMAGE_EXT:
            loose.setdefault(re.sub(r"[_-]?\d+$", "", p.stem), []).append(p.name)
    for prefix, names in sorted(loose.items()):
        if prefix not in PENDING_PHOTO_SETS:
            errors.append(f"{len(names)} loose photos content/travelog/{prefix}_*.* have no post "
                          f"(move them into a content/travelog/<date>-{prefix}/ bundle)")

    for e in errors:
        print(f"::error::{e}")
    if errors:
        return 1
    print(f"OK /travelog/ = {title_of(index)!r}; {len(slugs)} posts: {', '.join(slugs)}; "
          f"{len(LEGACY_URLS)} legacy redirects")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
