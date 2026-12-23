"""Translate the text inside the SVG figures.

    pip install fonttools
    python tools/translate/figures.py pt-br chapter_stack_and_queue --list
    python tools/translate/figures.py pt-br chapter_stack_and_queue

The figures place every word at a fixed position and embed only the letters they
use. For each label found in `tools/translate/<edition>/figures.json` this script
writes the translation in the original style, moves or widens the label (and the
box behind it) and embeds the letters that are now needed. It reads `en/docs`,
writes `<edition>/docs` and warns about labels that touch something else.

Memory format: `{"titles": {...}, "labels": {...}, "files": {...}}`. Lines of a
label are separated by "\\n"; code and highlighted words go between backticks. "files"
holds exceptions for one figure, by its file name without extension.
A translation can also be `{"text": "...", "anchor": "left|center|right",
"scale": 0.9, "dx": 0}`.
"""

from __future__ import annotations

import argparse
import base64
import copy
import hashlib
import io
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FONT_CACHE = Path(__file__).parent / ".fonts"
SVG = "{http://www.w3.org/2000/svg}"
CANVAS = (4, 956)

# family in the figures -> (cached file, variable-font location or None)
FAMILIES = {
    "ha-32d1135d838905d4": ("Inter.ttf", {"wght": 400, "opsz": 14}),
    "ha-73b3e64e41ff103e": ("Inter.ttf", {"wght": 600, "opsz": 14}),
    "ha-a391a579685c73b2": ("JetBrainsMono-Regular.ttf", None),
    "ha-d76c03095e0a8790": ("JetBrainsMono-SemiBold.ttf", None),
}
MONO = {"ha-a391a579685c73b2", "ha-d76c03095e0a8790"}
SOURCES = {  # name -> (url, sha256); all under the SIL Open Font License
    "Inter.ttf": (
        "https://raw.githubusercontent.com/google/fonts/e1d6480102fed30739fead0faee463101f892c8f/ofl/inter/Inter%5Bopsz,wght%5D.ttf",
        "29160a80ff49ddcab2c97711247e08b1fab27a484a329ce8b813d820dc559031"),
    "JetBrainsMono-Regular.ttf": (
        "https://raw.githubusercontent.com/JetBrains/JetBrainsMono/v2.304/fonts/ttf/JetBrainsMono-Regular.ttf",
        "a0bf60ef0f83c5ed4d7a75d45838548b1f6873372dfac88f71804491898d138f"),
    "JetBrainsMono-SemiBold.ttf": (
        "https://raw.githubusercontent.com/JetBrains/JetBrainsMono/v2.304/fonts/ttf/JetBrainsMono-SemiBold.ttf",
        "1b3bfa1ed5665a4ce3f9feb68d2d4e40e70bf8b4b7d9a3edd418f321b4e166a0"),
}


# --- fonts -----------------------------------------------------------------

class Fonts:
    def __init__(self):
        self.loaded: dict[str, object] = {}
        self.data: dict[str, bytes] = {}

    def full(self, family: str):
        from fontTools import subset
        from fontTools.ttLib import TTFont
        from fontTools.varLib.instancer import instantiateVariableFont

        if family not in self.loaded:
            name, location = FAMILIES[family]
            path = FONT_CACHE / name
            if not path.exists():
                url, digest = SOURCES[name]
                with urllib.request.urlopen(url, timeout=60) as response:
                    data = response.read()
                if hashlib.sha256(data).hexdigest() != digest:
                    raise RuntimeError(f"unexpected content for {url}")
                FONT_CACHE.mkdir(exist_ok=True)
                path.write_bytes(data)
            # Working on the whole font is slow, so keep a small static copy.
            small = path.with_name(f"small-{family}.ttf")
            if not small.exists():
                font = TTFont(path)
                if location:
                    font = instantiateVariableFont(font, location)
                subsetter = subset.Subsetter(subset.Options(hinting=False, notdef_outline=True))
                subsetter.populate(unicodes=[*range(0x20, 0x250), *range(0x2000, 0x2300)])
                subsetter.subset(font)
                font.save(small)
            path = small
            self.data[family] = path.read_bytes()
            self.loaded[family] = TTFont(path)
        return self.loaded[family]

    def width(self, text: str, family: str, size: float) -> float:
        if family not in FAMILIES:
            return size * 0.225 * len(text)  # only spaces and "…" use other fonts
        font = self.full(family)
        cmap, metrics = font.getBestCmap(), font["hmtx"]
        units = sum(metrics[cmap[ord(character)]][0] for character in text)
        return units / font["head"].unitsPerEm * size

    def subset(self, family: str, characters: set[str], embedded: str) -> str:
        """Return the base64 WOFF with `characters`, named like the `embedded` one."""
        from fontTools import subset
        from fontTools.ttLib import TTFont

        self.full(family)
        font = TTFont(io.BytesIO(self.data[family]), recalcTimestamp=False)
        options = subset.Options(hinting=False, notdef_outline=True)
        subsetter = subset.Subsetter(options)
        subsetter.populate(text="".join(sorted(characters)))
        subsetter.subset(font)
        font["name"] = TTFont(io.BytesIO(base64.b64decode(embedded)))["name"]
        font.flavor = "woff"
        buffer = io.BytesIO()
        font.save(buffer)
        return base64.b64encode(buffer.getvalue()).decode("ascii")


# --- geometry --------------------------------------------------------------

def parse_transform(value: str | None):
    matrix = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
    for name, arguments in re.findall(r"(\w+)\(([^)]*)\)", value or ""):
        numbers = [float(n) for n in re.split(r"[\s,]+", arguments.strip())]
        if name == "translate":
            step = (1, 0, 0, 1, numbers[0], numbers[1] if len(numbers) > 1 else 0)
        elif name == "scale":
            step = (numbers[0], 0, 0, numbers[-1], 0, 0)
        elif name == "matrix":
            step = tuple(numbers)
        else:
            raise ValueError(f"transform {name}")
        matrix = multiply(matrix, step)
    return matrix


def multiply(m, n):
    a, b, c, d, e, f = m
    g, h, i, j, k, l = n
    return (a * g + c * h, b * g + d * h, a * i + c * j, b * i + d * j,
            a * k + c * l + e, b * k + d * l + f)


def path_points(data: str):
    tokens = re.findall(r"[A-Za-z]|-?[\d.]+(?:e-?\d+)?", data)
    sizes = {"M": 2, "L": 2, "Q": 4, "C": 6, "A": 7, "H": 1, "V": 1}
    points, position, command = [], 0, "M"
    while position < len(tokens):
        if tokens[position].isalpha():
            command = tokens[position]
            position += 1
            continue
        numbers = [float(n) for n in tokens[position:position + sizes[command]]]
        position += sizes[command]
        if command == "A":
            numbers = numbers[5:]
        if command == "H":
            numbers = [numbers[0], points[-1][1]]
        if command == "V":
            numbers = [points[-1][0], numbers[0]]
        points += list(zip(numbers[::2], numbers[1::2]))
    return points


def shape_box(element, matrix):
    tag, get = element.tag.removeprefix(SVG), lambda name: float(element.get(name, 0))
    if tag == "rect":
        x, y, w, h = get("x"), get("y"), get("width"), get("height")
        points = [(x, y), (x + w, y), (x, y + h), (x + w, y + h)]
    elif tag == "ellipse":
        points = [(get("cx") + sx * get("rx"), get("cy") + sy * get("ry"))
                  for sx in (-1, 1) for sy in (-1, 1)]
    elif tag == "path":
        points = path_points(element.get("d"))
    else:
        return None
    a, b, c, d, e, f = matrix
    xs = [a * x + c * y + e for x, y in points]
    ys = [b * x + d * y + f for x, y in points]
    return min(xs), min(ys), max(xs), max(ys)


def overlap(p, q, margin=0.0):
    return (p[0] < q[2] + margin and q[0] < p[2] + margin
            and p[1] < q[3] + margin and q[1] < p[3] + margin)


def touches(new, old, shape):
    """Whether a label got too close to a shape it was clear of before."""
    return overlap(new, shape, 3) and not overlap(old, shape, 3)


def contains(outer, inner):
    return (outer[0] <= inner[0] + 1 and outer[1] <= inner[1] + 1
            and outer[2] >= inner[2] - 1 and outer[3] >= inner[3] - 1)


# --- labels ----------------------------------------------------------------

class Fragment:
    def __init__(self, element, fonts):
        self.element = element
        self.text = element.text or ""
        self.family = element.get("font-family")
        self.size = float(element.get("font-size"))
        self.x = float(element.get("x"))
        self.y = float(element.get("y"))
        self.end = self.x + fonts.width(self.text, self.family, self.size)
        self.mono = self.family in MONO

    def stands_out(self, base) -> bool:
        """Code, or a word in another colour or weight."""
        look = ("fill", "font-weight")
        return self.mono or any(self.element.get(a) != base.element.get(a) for a in look)


class Label:
    """The text of one shape: lines of fragments, as drawn."""

    def __init__(self, group, matrix, fonts):
        self.group, self.matrix, self.fonts = group, matrix, fonts
        fragments = [Fragment(t, fonts) for t in group.findall(SVG + "text")]
        rows: dict[float, list[Fragment]] = {}
        for fragment in fragments:
            rows.setdefault(fragment.y, []).append(fragment)
        self.lines = []
        for row in rows.values():
            while row and not row[-1].text.strip():
                row.pop()
            if row:
                self.lines.append(row)

    @staticmethod
    def is_prose(line) -> bool:
        return any(not f.mono and re.search(r"[A-Za-z]", f.text) for f in line)

    @staticmethod
    def base(line):
        """The fragment that sets the style of the words in a line."""
        return next((f for f in line if not f.mono and re.search(r"[A-Za-z]", f.text)), line[0])

    @classmethod
    def markup(cls, line) -> str:
        """Plain text with `highlights` in backticks and list numbers ending in a tab."""
        out, code, base = "", False, cls.base(line)
        for index, fragment in enumerate(line):
            blank = not fragment.text.strip()
            special = fragment.stands_out(base)
            if special and not blank and not code:
                out, code = out + "`", True
            elif code and not special and not blank:
                stripped = out.rstrip(" ")
                out, code = stripped + "`" + out[len(stripped):], False
            out += fragment.text
            following = line[index + 1] if index + 1 < len(line) else None
            if following and following.x - fragment.end > 8:
                out += "\t"
        return out + "`" if code else out

    def key(self) -> str:
        return "\n".join(self.markup(line) for line in self.lines if self.is_prose(line))

    def box(self):
        """Bounds of the drawn text in figure coordinates (unrotated labels)."""
        e, f = self.matrix[4], self.matrix[5]
        size = self.lines[0][0].size
        return (e + min(line[0].x for line in self.lines), f + self.lines[0][0].y - size * 0.75,
                e + max(line[-1].end for line in self.lines), f + self.lines[-1][0].y + size * 0.2)

    def alignment(self):
        if len(self.lines) == 1:
            return None
        lefts = [line[0].x for line in self.lines]
        rights = [line[-1].end for line in self.lines]
        centers = [(a + b) / 2 for a, b in zip(lefts, rights)]
        spread = {name: max(v) - min(v) for name, v in
                  (("left", lefts), ("center", centers), ("right", rights))}
        return min(spread, key=spread.get)

    def compose(self, line, text: str, scale: float):
        """Lay out `text` in the styles of `line`, starting at its left edge."""
        base = self.base(line)
        code_runs = [f for row in [line] + self.lines for f in row
                     if f.text.strip() and f.stands_out(base)]
        placed, x = [], line[0].x
        if "\t" in text:
            head, text = text.split("\t", 1)
            if head != line[0].text:
                raise ValueError(f"list number changed in {text!r}")
            placed.append((line[0], line[0].text, line[0].x))
            x = line[1].x
        codes = 0
        for index, piece in enumerate(text.split("`")):
            if not piece:
                continue
            style = base
            if index % 2:
                same = [f for f in code_runs if f.text == piece]
                style = (same or code_runs[codes:] or code_runs)[0]
                codes += 1
            placed.append((style, piece, x))
            x += self.fonts.width(piece, style.family, style.size * scale)
        return placed, x

    def add_lines(self, count: int):
        """Repeat the last line until there are `count`, centred on the original text."""
        size = self.lines[0][0].size
        middle = (self.lines[0][0].y + self.lines[-1][0].y) / 2
        rows = self.lines + [self.lines[-1]] * (count - len(self.lines))
        self.lines = []
        for index, row in enumerate(rows):
            y = middle + (index - (count - 1) / 2) * size * 1.2
            copies = [copy.deepcopy(f.element) for f in row]
            for element in copies:
                element.set("y", f"{y:.5f}")
            self.lines.append([Fragment(element, self.fonts) for element in copies])

    def rewrite(self, translation: str, scale: float):
        """Replace the text. Returns how much wider the label became."""
        old_box = self.box()
        alignment = self.alignment() or "left"
        targets = translation.split("\n")
        if len(targets) > len(self.lines) and all(self.is_prose(line) for line in self.lines):
            self.add_lines(len(targets))
        if len(targets) != sum(self.is_prose(line) for line in self.lines):
            raise ValueError(f"line count differs in {translation!r}")
        origin = min(line[0].x for line in self.lines)
        composed = []
        for line in self.lines:
            if self.is_prose(line):
                placed, end = self.compose(line, targets.pop(0), scale)
            else:
                placed, end = [(f, f.text, f.x) for f in line], line[-1].end
            composed.append((placed, line[0].x, end))
        width = max(end - start for _, start, end in composed)
        for child in self.group.findall(SVG + "text"):
            self.group.remove(child)
        counter, lines = 0, []
        for placed, start, end in composed:
            slack = width - (end - start)
            shift = origin - start + {"left": 0, "center": slack / 2, "right": slack}[alignment]
            row = []
            for style, text, x in placed:
                element = copy.deepcopy(style.element)
                element.text = text
                element.set("x", f"{x + shift:.5f}".rstrip("0").rstrip("."))
                element.set("y", placed[0][0].element.get("y"))
                element.set("data-fragment", str(counter))
                if scale != 1:
                    element.set("font-size", f"{style.size * scale:.5f}")
                if text != style.text:
                    for name in ("data-list-owner", "data-list-paragraph"):
                        element.attrib.pop(name, None)
                self.group.append(element)
                row.append(Fragment(element, self.fonts))
                counter += 1
            lines.append(row)
        self.lines = lines
        return width - (old_box[2] - old_box[0])

    def shift(self, dx: float):
        e = self.matrix[4] + dx
        self.matrix = (*self.matrix[:4], e, self.matrix[5])
        numbers = re.findall(r"-?[\d.]+", self.group.get("transform"))
        numbers[4] = f"{float(numbers[4]) + dx:.5f}"
        self.group.set("transform", f"matrix({' '.join(numbers)})")


# --- figures ---------------------------------------------------------------

class Memory:
    def __init__(self, path: Path):
        data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
        self.titles = data.get("titles", {})
        self.labels = data.get("labels", {})
        self.files = data.get("files", {})
        self.missing: dict[str, dict[str, None]] = {"titles": {}, "labels": {}}

    def label(self, figure: str, key: str):
        found = self.files.get(figure, {}).get(key, self.labels.get(key))
        if found is None:  # "Step 3" -> "Step {n}"
            numbers = re.findall(r"\d+", key)
            found = self.labels.get(re.sub(r"\d+", "{n}", key))
            if isinstance(found, str):
                for number in numbers:
                    found = found.replace("{n}", number, 1)
        if found is None:
            self.missing["labels"].setdefault(key)
            return None
        return found if isinstance(found, dict) else {"text": found}


def visible(paint) -> bool:
    return paint.get("fill", "none") != "none" or paint.get("stroke", "none") != "none"


def translate(path: Path, memory: Memory, fonts: Fonts):
    """Return (new SVG, warnings) for one figure."""
    figure = path.stem
    root = ET.fromstring(path.read_text(encoding="utf-8"))
    labels, shapes, seen = [], [], set()

    def visit(element, matrix, paint):
        matrix = multiply(matrix, parse_transform(element.get("transform")))
        paint = element if element.get("fill") or element.get("stroke") else paint
        if element.tag == SVG + "g" and element.find(SVG + "text") is not None:
            labels.append(Label(element, matrix, fonts))
        box = shape_box(element, matrix)
        if box and paint is not None and visible(paint) and box[2] - box[0] < 940:
            # A shape is often drawn twice, once for the fill and once for the outline.
            shapes.append({"element": element, "box": box})
        for child in element:
            if child.tag not in (SVG + "defs", SVG + "style", SVG + "title"):
                visit(child, matrix, paint)

    visit(root, parse_transform(None), None)
    title = root.find(SVG + "title")
    if title.text in memory.titles:
        title.text = memory.titles[title.text]
    else:
        memory.missing["titles"].setdefault(title.text)

    changes = []
    for label in labels:
        key = label.key() if label.lines else ""
        if not key:
            continue
        entry = memory.label(figure, key)
        if entry is None:
            continue
        if label.matrix[1] or label.matrix[2]:
            raise ValueError(f"{figure}: rotated label {key!r}")
        changes.append((label, entry, label.box()))

    for label, entry, before in changes:
        behind = [s for s in shapes if s["element"].tag == SVG + "rect" and contains(s["box"], before)
                  and s["box"][3] - s["box"][1] < (before[3] - before[1]) + 60]
        backgrounds = [s for s in behind
                       if s["box"] == min(behind, key=lambda s: s["box"][2] - s["box"][0])["box"]]
        others = [s for s in shapes if s not in backgrounds and not contains(s["box"], before)]
        growth = label.rewrite(entry["text"], entry.get("scale", 1))

        anchor = entry.get("anchor")
        if not anchor and backgrounds:
            in_label = any(s["element"] in list(label.group.iter()) for s in backgrounds)
            anchor = "left" if in_label else "center"
        if not anchor and label.alignment():
            anchor = label.alignment()
        if not anchor:  # one free line: grow away from the closest neighbour
            beside = [s["box"] for s in others if s["box"][1] < before[3] and s["box"][3] > before[1]]
            left = min([before[0] - b[2] for b in beside if b[2] <= before[0] + 3] or [999])
            right = min([b[0] - before[2] for b in beside if b[0] >= before[2] - 3] or [999])
            anchor = "center" if min(left, right) > 60 else "left" if left < right else "right"
        outer = backgrounds[0]["box"] if backgrounds else before

        def placed(side):
            """Offset when growing from `side`, and how many shapes that would touch."""
            dx = {"left": 0, "center": -growth / 2, "right": -growth}[side] + entry.get("dx", 0)
            low, high = outer[0] + dx, outer[2] + dx + growth
            dx += min(CANVAS[1] - high, 0) or max(CANVAS[0] - low, 0)
            box = (outer[0] + dx, outer[1], outer[2] + dx + growth, outer[3])
            return dx, sum(touches(box, outer, s["box"]) for s in others)

        # Prefer the original anchor, but change side rather than cover a shape.
        sides = [anchor] if "anchor" in entry else [anchor, "left", "right", "center"]
        dx = min((placed(side) for side in sides), key=lambda option: option[1])[0]
        label.shift(dx)
        for shape in backgrounds:
            element = shape["element"]
            element.set("width", f"{float(element.get('width')) + growth:.5f}")
            if element not in list(label.group.iter()):
                element.set("x", f"{float(element.get('x', 0)) + dx:.5f}")
            box = shape["box"]
            shape["box"] = (box[0] + dx, box[1], box[2] + dx + growth, box[3])
        label.background = backgrounds[0]["box"] if backgrounds else None
        own = label.group.find(f"{SVG}g/{SVG}rect")
        if own is not None and not any(s["element"] is own for s in backgrounds):
            own.set("width", f"{float(own.get('width')) + growth:.5f}")
        label.before = before

    warnings = []
    for label, entry, before in changes:
        name = entry["text"].replace("\n", " / ")
        box = label.background or label.box()
        if box[0] < CANVAS[0] - 1 or box[2] > CANVAS[1] + 1:
            warnings.append(f"{figure}: {name!r} leaves the figure ({box[0]:.0f} to {box[2]:.0f})")
        touched = [s["box"] for s in shapes
                   if s["box"] != label.background and not contains(s["box"], label.box())
                   and touches(box, before, s["box"])]
        if touched:
            places = ", ".join(str(round(x)) for x in sorted({b[0] for b in touched}))
            warnings.append(f"{figure}: {name!r} touches shapes at x={places}")
        for other in labels:
            if other is label or not other.lines or other.matrix[1] or other.matrix[2]:
                continue
            if overlap(box, other.box(), 5):
                warnings.append(f"{figure}: {name!r} is too close to {other.markup(other.lines[0])!r}")

    style = root.find(SVG + "style")
    used: dict[str, set[str]] = {}
    for text in root.iter(SVG + "text"):
        used.setdefault(text.get("font-family"), set()).update(text.text or "")

    def face(match):
        family, data = match[2], match[4]
        if family not in FAMILIES:
            return match[0]
        if family not in used:
            return ""
        return match[1] + family + match[3] + fonts.subset(family, used[family], data) + match[5]

    style.text = re.sub(
        r'(@font-face\{font-family:")([\w-]+)(".*?base64,)([^)]+)(\)[^}]*\}\n?)', face, style.text).strip()
    embedded = set(re.findall(r'font-family:"([\w-]+)"', style.text))
    if set(used) - embedded:
        raise ValueError(f"{figure}: no font for {set(used) - embedded}")
    return ET.tostring(root, encoding="unicode"), sorted(set(warnings))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("edition")
    parser.add_argument("chapter")
    parser.add_argument("--list", action="store_true", help="print the labels still missing")
    options = parser.parse_args()

    ET.register_namespace("", "http://www.w3.org/2000/svg")
    memory = Memory(Path(__file__).parent / options.edition / "figures.json")
    fonts = Fonts()
    source, target = ROOT / "en/docs", ROOT / options.edition / "docs"
    results, warnings = {}, []
    for path in sorted((source / options.chapter).rglob("*.svg")):
        svg, notes = translate(path, memory, fonts)
        results[target / path.relative_to(source)] = svg
        warnings += notes
    missing = {kind: list(keys) for kind, keys in memory.missing.items() if keys}
    if missing:
        print(json.dumps(missing, ensure_ascii=False, indent=2))
        return 0 if options.list else 1
    if options.list:
        return 0
    for path, svg in results.items():
        path.write_text(svg, encoding="utf-8", newline="\n")
    print("\n".join(warnings))
    print(f"{len(results)} figures written, {len(warnings)} warnings")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
