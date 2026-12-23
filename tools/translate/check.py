"""Check translated chapters against the English edition.

    python tools/translate/check.py pt-br                           # every translated chapter
    python tools/translate/check.py pt-br chapter_stack_and_queue

A chapter counts as translated once its index.md differs from the English one.
Checks: same files; same structure, formulas, code spans, links and images in
the pages; code identical outside comments and messages; same structure and
numbers in the figure descriptions; no English left; no term the glossary avoids.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

from codetext import LANGUAGES, map_source, split_placeholders, split_units
from descriptions import FACTS, STRUCTURAL

ROOT = Path(__file__).resolve().parents[2]
ENGLISH = re.compile(
    r"\b(the|and|of|with|from|this|that|is|are|when|which|into|to|get|"
    r"check|initialize|return|add|element|node|queue|stack|list|array)\b", re.I)


CHINESE = re.compile(r"[\u3000-\u303f\u4e00-\u9fff\uff00-\uffef]")


def problems_in_page(source: str, target: str):
    """Compare what must not change between two Markdown pages."""
    patterns = {
        "headings": r"^#+(?= )",
        "admonitions": r"^ *(?:\?\?\?|!!!) \w+",
        "tabs": r'^ *=== ".*"',
        "fences": r"^ *```.*",
        "markers": r"^\[file\].*|^ *@tutor \S+|<id>|<!--.*?-->",
        "list items": r"^ *(?:-|\d+\.) ",
        "images": r"\]\(([^)\s]+\.(?:svg|png|jpg))\)",
        "links": r"\]\((?!\S+\.(?:svg|png|jpg)\))([^)\s]+)\)(?:\{[^}]*\})?",
        "table rows": r"^\|(?= )",
    }
    for name, pattern in patterns.items():
        a, b = (re.findall(pattern, text, re.M) for text in (source, target))
        if a != b:
            yield f"{name} differ: {len(a)} in English, {len(b)} here"
    without_code = [re.sub(r"^```.*?^```", "", t, flags=re.S | re.M) for t in (source, target)]
    # A name may be repeated or replaced by a pronoun, so code spans are not counted.
    for name, pattern, collect in (("formulas", r"\$[^$\n]+\$", Counter), ("code spans", r"`[^`\n]+`", set)):
        a, b = (collect(re.findall(pattern, text)) for text in without_code)
        if a != b:
            yield f"{name} differ: missing {sorted(a - b)}, extra {sorted(b - a)}"
    if source.count("\n") != target.count("\n"):
        yield "number of lines differs"


def page_prose(text: str) -> str:
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    text = re.sub(r"<!--.*?-->|`[^`\n]*`|\$[^$\n]*\$|\]\([^)]*\)|\{[^}]*\}|<[^>]+>|@tutor \S+", " ", text)
    text = re.sub(r"!\[\w+(?=\s)", " ", text)  # file names used as alternative text
    text = text.replace("**", "")
    return re.sub(r"\*(?!\*)[^*\n]+\*(?!\*)", " ", text)  # foreign words are in italics


def code_facts(path: Path, text: str):
    """The code of a file, and the prose of its comments and messages."""
    prose: list[str] = []

    def blank(kind: str, part: str) -> str:
        kept = ""
        for piece, translatable in split_units(kind, part):
            if not translatable:
                kept += piece
            elif kind == "comment":
                prose.append(piece)
            else:
                pieces = split_placeholders(piece)
                kept += "".join(p for p, is_placeholder in pieces if is_placeholder)
                prose.append(" ".join(p for p, is_placeholder in pieces if not is_placeholder))
        return kept

    return map_source(path, text, blank), prose


def json_shape(value, key=None):
    if isinstance(value, dict):
        return {k: json_shape(v, k) for k, v in value.items()}
    if isinstance(value, list):
        return [json_shape(item, key) for item in value]
    if isinstance(value, str) and key not in STRUCTURAL:
        return sorted(FACTS.findall(value))
    return value


def json_prose(value, key=None):
    if isinstance(value, dict):
        for k, v in value.items():
            yield from json_prose(v, k)
    elif isinstance(value, list):
        for item in value:
            yield from json_prose(item, key)
    elif isinstance(value, str) and key not in STRUCTURAL:
        yield value


def avoided_terms(edition: Path):
    """Read the "Não usar" column of the glossary."""
    terms = {}
    for line in (edition / "GLOSSARIO.md").read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) == 6 and cells[3] not in ("Não usar", "---", ""):
            for term in cells[3].split(","):
                terms[term.strip()] = cells[2]
    return {re.compile(rf"\b{re.escape(term)}s?\b", re.I): (term, chosen)
            for term, chosen in terms.items()}


def check_chapter(edition: str, chapter: str):
    english, translated = ROOT / "en", ROOT / edition
    avoided = avoided_terms(translated)
    prose: list[tuple[Path, str]] = []

    docs = sorted((english / "docs" / chapter).rglob("*"))
    codes = sorted((english / "codes").glob(f"*/{chapter}/**/*"))
    for source in docs + codes:
        if not source.is_file():
            continue
        name = source.relative_to(english)
        target = translated / name
        if not target.exists():
            yield f"{name.as_posix()}: missing"
            continue
        if source.suffix not in (".md", ".json", ".svg", *LANGUAGES):
            if source.read_bytes() != target.read_bytes() and source.suffix != ".txt":
                yield f"{name.as_posix()}: should be identical"
            continue
        a, b = source.read_text(encoding="utf-8"), target.read_text(encoding="utf-8")
        found = []
        if name.parts[0] == "codes":
            (code_a, _), (code_b, words) = code_facts(source, a), code_facts(target, b)
            if code_a != code_b:
                found.append("code changed outside comments and messages")
            prose += [(name, piece) for piece in words]
        elif source.suffix == ".md":
            found += problems_in_page(a, b)
            prose += [(name, line) for line in page_prose(b).splitlines()]
        elif source.suffix == ".json":
            data_a, data_b = json.loads(a), json.loads(b)
            if json_shape(data_a) != json_shape(data_b):
                found.append("structure or numbers differ")
            prose += [(name, piece) for piece in json_prose(data_b)]
        else:
            words = re.findall(r'font-family="ha-(?:32d1|73b3)[^>]*>([^<]*)<', b)
            prose += [(name, piece) for piece in [*words, *re.findall(r"<title>(.*?)<", b)]]
        for problem in found:
            yield f"{name.as_posix()}: {problem}"

    for name, text in prose:
        hits = {hit.lower() for hit in ENGLISH.findall(re.sub(r"\S*[.:_()#/=]\S*", " ", text))}
        # Names shared with the code ("rear aponta para node") are not left-over English.
        limit = 2 if name.parts[0] == "codes" or name.suffix == ".json" else 1
        if len(hits) >= limit:
            yield f"{name.as_posix()}: English left? {text.strip()[:90]!r}"
        if CHINESE.search(text):
            yield f"{name.as_posix()}: Chinese left? {text.strip()[:90]!r}"
        for pattern, (term, chosen) in avoided.items():
            if name.parts[0] != "codes" and pattern.search(text):
                yield f"{name.as_posix()}: {term!r} should be {chosen!r}: {text.strip()[:80]!r}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("edition")
    parser.add_argument("chapters", nargs="*")
    options = parser.parse_args()
    chapters = options.chapters
    if not chapters:
        for index in sorted((ROOT / "en/docs").glob("chapter_*/index.md")):
            mine = ROOT / options.edition / index.relative_to(ROOT / "en")
            if mine.exists() and mine.read_text(encoding="utf-8") != index.read_text(encoding="utf-8"):
                chapters.append(index.parent.name)
    total = 0
    for chapter in chapters:
        problems = list(dict.fromkeys(check_chapter(options.edition, chapter)))
        total += len(problems)
        print(f"{chapter}: {len(problems)} problems")
        print("".join(f"  {problem}\n" for problem in problems), end="")
    return 1 if total else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
