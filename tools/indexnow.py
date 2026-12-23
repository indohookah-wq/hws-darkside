#!/usr/bin/env python3
"""Tell Bing, Yandex, Seznam, Naver and the other IndexNow engines which pages of hws-darkside.com changed.

Run by .github/workflows/indexnow.yml after every successful GitHub Pages deploy (Alex, 23.12.2026:
«we must be found by HWS in every search engine»). Google does not use IndexNow: it reads sitemap.xml,
which robots.txt lists.

    python3 tools/indexnow.py          pages changed by the last commit (only pages listed in sitemap.xml)
    python3 tools/indexnow.py --all    every page of sitemap.xml

The key file /<KEY>.txt must stay in the root of the site. The script never fails the workflow.
"""
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

KEY = "7aa539680fa6a755adc1d14eb9dce8ce"
HOST = "hws-darkside.com"
SITE = f"https://{HOST}"
ROOT = Path(__file__).resolve().parent.parent
HOMES = [f"{SITE}/"] + [f"{SITE}/{l}/" for l in ("id", "ru", "fr", "zh", "ja", "ar", "hi")]
# Files that change what the main pages show, although the main pages themselves did not change.
HOME_ASSETS = ("i18n.js", "articles.js", "home/", "brand/")


def sitemap_urls():
    return re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))


def changed_urls():
    try:
        out = subprocess.run(["git", "diff", "--name-only", "HEAD~1", "HEAD"], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print("git diff failed:", e)
        return []
    urls = set()
    for f in out.split():
        if f.endswith("index.html"):
            urls.add(f"{SITE}/{f[:-len('index.html')]}")
        elif f.startswith(HOME_ASSETS):
            urls.update(HOMES)
    return sorted(urls)


def main():
    known = set(sitemap_urls())
    urls = sorted(known) if "--all" in sys.argv else [u for u in changed_urls() if u in known]
    if not urls:
        print("IndexNow: no changed pages from sitemap.xml, nothing to send")
        return
    body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"{SITE}/{KEY}.txt",
                       "urlList": urls[:10000]}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: sent {len(urls)} pages, answer {r.status}")
    except urllib.error.HTTPError as e:
        print(f"IndexNow: answer {e.code} {e.reason} for {len(urls)} pages")
    except Exception as e:  # network trouble must not fail the deploy chain
        print("IndexNow: not sent:", e)
    for u in urls[:20]:
        print("  ", u)


if __name__ == "__main__":
    main()
