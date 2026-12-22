"""Dark-theme variants of the SVG figures.

dark_palette.json maps "kind|attribute|light colour" to the dark colour. It was
derived from the light/dark pairs published by upstream; regenerate it with
    python tools/build/figures.py path/to/upstream/gh-pages/en
"""

import collections
import json
import re
import sys
from pathlib import Path

PALETTE = Path(__file__).with_name("dark_palette.json")
COLOR = re.compile(r'\b(fill|stroke|stop-color|flood-color|color)="([^"]*)"')
TAG = re.compile(r"<([a-zA-Z][\w:-]*)\b[^>]*>")


def colors(svg):
    """Yield (kind, attribute, value) for every colour attribute, in document order."""
    for tag in TAG.finditer(svg):
        kind = "text" if tag.group(1) in ("text", "tspan") else "shape"
        for attr, value in COLOR.findall(tag.group(0)):
            yield kind, attr, value


def darken(svg, palette):
    def tag(match):
        kind = "text" if match.group(1) in ("text", "tspan") else "shape"
        return COLOR.sub(
            lambda m: f'{m[1]}="{palette.get(f"{kind}|{m[1]}|{m[2].lower()}", m[2])}"', match.group(0)
        )

    return TAG.sub(tag, svg)


def write_dark_variants(docs):
    palette = json.loads(PALETTE.read_text(encoding="utf-8"))
    for path in Path(docs).glob("chapter_*/*.assets/*.svg"):
        if not path.name.endswith(".dark.svg"):
            svg = path.read_text(encoding="utf-8")
            path.with_suffix(".dark.svg").write_text(darken(svg, palette), encoding="utf-8", newline="\n")


def derive(published):
    votes = collections.defaultdict(collections.Counter)
    for dark in Path(published).glob("chapter_*/*.assets/*.dark.svg"):
        light = dark.with_name(dark.name.replace(".dark.svg", ".svg"))
        a = list(colors(light.read_text(encoding="utf-8")))
        b = list(colors(dark.read_text(encoding="utf-8")))
        if [x[:2] for x in a] != [x[:2] for x in b]:
            continue
        for (kind, attr, before), (_, _, after) in zip(a, b):
            votes[f"{kind}|{attr}|{before.lower()}"][after] += 1
    palette = {key: counts.most_common(1)[0][0] for key, counts in sorted(votes.items())}
    PALETTE.write_text(json.dumps(palette, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(palette)} colour rules written to {PALETTE}")


if __name__ == "__main__":
    derive(sys.argv[1])
