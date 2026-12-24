#!/usr/bin/env python3
"""Fail the build if a sidebar menu link opens a page about something else.

A menu entry in config/_default/languages.toml can pin what its target page must be:

    [[zh-tw.menu.main]]
      identifier = 'travelog'
      name = '遊記'
      url = '/travelog/'
      [zh-tw.menu.main.params]
        expect_title = '遊記'

After `hugo` has built ./public, this script opens public/<url>/index.html and
checks that its <title> contains `expect_title`. It exists because the Okinawa guide
at /travelog/ was overwritten twice (2026-11-01 Neihu, 2026-11-15 Jiantanshan) by
new vlog posts that reused `url: "/travelog/"`, while the menu still said 沖繩遊記 2027.
Since 2026-12-24 /travelog/ is the 遊記 index of all travel posts.

Usage: python3 tools/check_menu_targets.py [public_dir]
"""
import html
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def menu_expectations(languages_toml: Path):
    data = tomllib.loads(languages_toml.read_text(encoding="utf-8"))
    for lang, cfg in data.items():
        for item in cfg.get("menu", {}).get("main", []):
            expect = item.get("params", {}).get("expect_title")
            if expect:
                yield lang, item["name"], item["url"], expect


def page_title(public: Path, url: str):
    page = public / url.strip("/") / "index.html"
    if not page.is_file():
        return None
    m = re.search(r"<title>(.*?)</title>", page.read_text(encoding="utf-8"), re.S)
    return html.unescape(m.group(1)).strip() if m else ""


def main(argv):
    public = Path(argv[1]) if len(argv) > 1 else ROOT / "public"
    checks = list(menu_expectations(ROOT / "config/_default/languages.toml"))
    if not checks:
        print("::error::no menu entry declares params.expect_title; nothing guarded")
        return 1
    failed = 0
    for lang, name, url, expect in checks:
        title = page_title(public, url)
        if title is None:
            print(f"::error::[{lang}] menu '{name}' -> {url}: page not built")
            failed += 1
        elif expect not in title:
            print(f"::error::[{lang}] menu '{name}' -> {url}: title {title!r} lacks {expect!r}")
            failed += 1
        else:
            print(f"OK [{lang}] menu '{name}' -> {url}: {title}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
