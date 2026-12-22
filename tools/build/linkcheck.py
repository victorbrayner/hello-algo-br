"""Check that every local reference in a built site points to an existing file.

Usage: python tools/build/linkcheck.py build/pt-br/site
"""

import os
import re
import sys
from urllib.parse import unquote, urlsplit

ATTRIBUTES = r'\b(?:src|href|data-home-src|data-hero-fallback|data-home-video|data-home-poster)="([^"]*)"'


def main(root):
    broken, total = {}, 0
    for folder, _, names in os.walk(root):
        for name in names:
            if not name.endswith(".html"):
                continue
            page = os.path.join(folder, name)
            with open(page, encoding="utf-8") as file:
                html = file.read()
            for value in re.findall(ATTRIBUTES, html):
                url = urlsplit(value)
                if url.scheme or url.netloc or not url.path:
                    continue
                path = unquote(url.path)
                base = root if path.startswith("/") else folder
                target = os.path.join(base, path.lstrip("/"))
                if os.path.isdir(target):
                    target = os.path.join(target, "index.html")
                total += 1
                if not os.path.exists(target):
                    broken.setdefault(value, os.path.relpath(page, root))
    for value, page in sorted(broken.items()):
        print(f"broken: {value} (first seen in {page})")
    print(f"{total} local references, {len(broken)} distinct broken")
    return 1 if broken or not total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
