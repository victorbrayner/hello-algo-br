"""Compare generated Markdown with the upstream "docs" branch.

    python tools/build/compare.py build/en/docs path/to/upstream/en/docs [-v N]
"""

import argparse
import difflib
import re
from pathlib import Path


def normalize(text):
    # The "docs" branch has no figure descriptions; upstream adds them to the HTML later
    text = re.sub(r'^[ \t]*<div class="ha-sr-only figure-description"[^>]*>.*$', "", text, flags=re.M)
    # Upstream wraps cover JPEGs in SVG; this build keeps the JPEG
    text = re.sub(r"(assets/covers/\w+)\.(jpg|svg)", r"\1", text)
    return [line.rstrip() for line in text.split("\n") if line.strip()]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ours", type=Path)
    parser.add_argument("upstream", type=Path)
    parser.add_argument("-v", "--verbose", type=int, default=0, help="diff lines to print")
    parser.add_argument("-f", "--filter", default="")
    args = parser.parse_args()

    total, different, printed = 0, [], 0
    for golden in sorted(args.upstream.rglob("*.md")):
        name = golden.relative_to(args.upstream).as_posix()
        total += 1
        a = normalize(golden.read_text(encoding="utf-8"))
        b = normalize((args.ours / name).read_text(encoding="utf-8"))
        if a == b:
            continue
        diff = list(difflib.unified_diff(a, b, "upstream", "ours", n=1, lineterm=""))
        different.append((sum(l[:1] in "+-" for l in diff) - 2, name))
        if args.filter in name and printed < args.verbose:
            print(f"##### {name}")
            for line in diff[2 : 2 + args.verbose - printed]:
                print(line[:170])
            printed += len(diff) - 2
    print(f"{total - len(different)}/{total} pages identical")
    for count, name in sorted(different, reverse=True)[:12]:
        print(f"  {count:5d} {name}")


if __name__ == "__main__":
    main()
