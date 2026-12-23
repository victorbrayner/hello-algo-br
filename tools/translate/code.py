"""Translate the comments and messages of the book's code.

    python tools/translate/code.py pt-br chapter_stack_and_queue           # write
    python tools/translate/code.py pt-br chapter_stack_and_queue --check   # verify only

Reads `en/codes`, looks every phrase up in the edition's translation memory
(`tools/translate/<edition>/code.json`) and writes `<edition>/codes`. The code
itself is never touched. Phrases missing from the memory are listed and nothing
is written, so the same phrase reads the same in every programming language.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from codetext import LANGUAGES, map_source, split_placeholders, split_units

ROOT = Path(__file__).resolve().parents[2]
RUBY_HEADING = re.compile(r"^(## )(.*?)( ###)$")
PROSE = re.compile(r"[A-Za-z]{2}")
# Strings that name something in the code instead of speaking to the reader.
NOT_PROSE = re.compile(r"^[\w./:-]*[./:_][\w./:-]*\w$|^\w+ =( \[)?$|^(true|false|fmt|testing)$")


class Memory:
    def __init__(self, entries: dict[str, str]):
        self.entries = entries
        self.missing: dict[str, Path] = {}
        self.used: set[str] = set()
        self.path = Path()

    def look_up(self, phrase: str) -> str:
        core = phrase.strip()
        if not PROSE.search(core):
            return phrase
        found = self.entries.get(core)
        ending = ""
        if found is None and core.endswith("."):
            found, ending = self.entries.get(core[:-1]), "."
            core = core[:-1]
        if found is None:
            self.missing.setdefault(phrase.strip(), self.path)
            return phrase
        self.used.add(core)
        start = len(phrase) - len(phrase.lstrip())
        return phrase[:start] + found + ending + phrase[len(phrase.rstrip()):]

    def translate(self, kind: str, text: str) -> str:
        out = ""
        for piece, translatable in split_units(kind, text):
            if not translatable:
                out += piece
            elif kind == "comment":
                heading = RUBY_HEADING.match(piece)
                out += (heading[1] + self.look_up(heading[2]) + heading[3]) if heading \
                    else self.look_up(piece)
            else:
                for part, is_placeholder in split_placeholders(piece):
                    keep = is_placeholder or NOT_PROSE.match(part.strip())
                    out += part if keep else self.look_up(part)
        return out


def chapter_files(codes: Path, chapter: str) -> list[Path]:
    files = [path for path in sorted(codes.glob(f"*/{chapter}/**/*")) if path.is_file()]
    return [path for path in files if path.suffix in LANGUAGES or path.suffix == ".md"]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("edition")
    parser.add_argument("chapter")
    parser.add_argument("--check", action="store_true", help="compare without writing")
    options = parser.parse_args()

    entries = json.loads(
        (Path(__file__).parent / options.edition / "code.json").read_text(encoding="utf-8"))
    memory = Memory(entries)
    source_root, target_root = ROOT / "en/codes", ROOT / options.edition / "codes"
    results: dict[Path, str] = {}
    for path in chapter_files(source_root, options.chapter):
        memory.path = path.relative_to(ROOT)
        source = path.read_text(encoding="utf-8")
        results[target_root / path.relative_to(source_root)] = map_source(
            path, source, memory.translate)

    if memory.missing:
        print(f"{len(memory.missing)} phrases missing from the memory:")
        for phrase, path in sorted(memory.missing.items()):
            print(f"  {json.dumps(phrase, ensure_ascii=False)}  ({path.as_posix()})")
        return 1

    stale = [path for path, text in results.items()
             if not path.exists() or path.read_text(encoding="utf-8") != text]
    if options.check:
        for path in stale:
            print(f"differs: {path.relative_to(ROOT).as_posix()}")
        print(f"{len(results)} files checked, {len(stale)} differ")
        return 1 if stale else 0
    for path in stale:
        path.write_text(results[path], encoding="utf-8", newline="\n")
    print(f"{len(results)} files, {len(stale)} written, {len(memory.used)} phrases used")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
