"""Translate the figure descriptions (`.a11y.json`) read by screen readers.

    python tools/translate/descriptions.py pt-br chapter_stack_and_queue --list
    python tools/translate/descriptions.py pt-br chapter_stack_and_queue
    python tools/translate/descriptions.py pt-br chapter_stack_and_queue --check

Phrases come from `tools/translate/<edition>/descriptions/<chapter>.json`.
Structure, ids and paths are copied from `en/docs`.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STRUCTURAL = {"book_path", "id", "kind", "schema_version", "frame_id", "row_header"}
WORD = re.compile(r"[A-Za-z]{2}")
CALL_ONLY = re.compile(r"^\w+\(\w*\)$")
# Facts a translation must repeat: calls, sequences, names in the code, numbers.
FACTS = re.compile(r"\w+\([^()\s]*\)|\w+_\w+|\d+")


def walk(value, change, key=None):
    if isinstance(value, dict):
        return {k: v if k in STRUCTURAL else walk(v, change, k) for k, v in value.items()}
    if isinstance(value, list):
        return [walk(item, change, key) for item in value]
    if isinstance(value, str) and WORD.search(value) and not CALL_ONLY.match(value):
        return change(value)
    return value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("edition")
    parser.add_argument("chapter")
    parser.add_argument("--list", action="store_true", help="print the phrases still missing")
    parser.add_argument("--check", action="store_true", help="compare without writing")
    options = parser.parse_args()

    memory_path = Path(__file__).parent / options.edition / "descriptions" / f"{options.chapter}.json"
    memory = json.loads(memory_path.read_text(encoding="utf-8")) if memory_path.exists() else {}
    missing: dict[str, None] = {}

    def change(phrase: str) -> str:
        if phrase not in memory:
            missing.setdefault(phrase)
        return memory.get(phrase, phrase)

    source_root, target_root = ROOT / "en/docs", ROOT / options.edition / "docs"
    results = {}
    for path in sorted((source_root / options.chapter).rglob("*.a11y.json")):
        translated = walk(json.loads(path.read_text(encoding="utf-8")), change)
        results[target_root / path.relative_to(source_root)] = (
            json.dumps(translated, ensure_ascii=False, indent=2) + "\n")

    if options.list:
        print(json.dumps(list(missing), ensure_ascii=False, indent=1))
        return 0
    problems = [f"missing: {phrase}" for phrase in missing]
    for phrase, translation in memory.items():
        if sorted(FACTS.findall(phrase)) != sorted(FACTS.findall(translation)):
            problems.append(f"facts differ:\n  {phrase}\n  {translation}")
    stale = [path for path, text in results.items()
             if not path.exists() or path.read_text(encoding="utf-8") != text]
    if options.check:
        problems += [f"differs: {path.relative_to(ROOT).as_posix()}" for path in stale]
    if problems:
        print("\n".join(problems))
        return 1
    if not options.check:
        for path in stale:
            path.write_text(results[path], encoding="utf-8", newline="\n")
    print(f"{len(results)} files, {len(memory)} phrases, {len(stale)} written")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
