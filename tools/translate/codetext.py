"""Separate the prose of a source file (comments and strings) from its code.

Good enough for the book's own examples, not a general purpose lexer.
`tokenize` returns (kind, text) pairs whose texts join back into the source;
kind is "code", "comment" or "string".
"""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import quote, unquote

C_LIKE = {"line": ["//"], "block": True, "quotes": '"'}

# interpolation: opening marker -> closing bracket
LANGUAGES = {
    ".c": C_LIKE,
    ".h": C_LIKE,
    ".cpp": C_LIKE,
    ".hpp": C_LIKE,
    ".java": C_LIKE,
    ".go": {**C_LIKE, "raw": "`"},
    ".rs": C_LIKE,
    ".zig": {"line": ["//"], "block": False, "quotes": '"'},
    ".cs": {**C_LIKE, "interpolation": ("{", "}")},
    ".kt": {**C_LIKE, "interpolation": ("${", "}")},
    ".swift": {**C_LIKE, "interpolation": ("\\(", ")")},
    ".dart": {**C_LIKE, "quotes": "\"'", "interpolation": ("${", "}")},
    ".js": {**C_LIKE, "quotes": "\"'`", "interpolation": ("${", "}")},
    ".ts": {**C_LIKE, "quotes": "\"'`", "interpolation": ("${", "}")},
    ".py": {"line": ["#"], "block": False, "quotes": "\"'", "triple": True,
            "interpolation": ("{", "}")},
    ".rb": {"line": ["#"], "block": False, "quotes": "\"'", "ruby_block": True,
            "interpolation": ("#{", "}")},
}

CHAR_LITERAL = re.compile(r"'(?:\\.[^']*|[^'\\\n])'")
FENCE_LANGUAGES = {
    "python": ".py", "cpp": ".cpp", "java": ".java", "csharp": ".cs", "go": ".go",
    "swift": ".swift", "javascript": ".js", "typescript": ".ts", "dart": ".dart",
    "rust": ".rs", "c": ".c", "kotlin": ".kt", "ruby": ".rb", "zig": ".zig",
}


def _string_end(source: str, start: int, quote: str, rules: dict, interpolated: bool) -> int:
    """Return the index just past the string that opens at `start`."""
    position = start + len(quote)
    opening, closing = rules.get("interpolation", (None, None))
    while position < len(source):
        if interpolated and opening and source.startswith(opening, position):
            depth = 1
            position += len(opening)
            bracket = opening[-1]
            while position < len(source) and depth:
                character = source[position]
                if character in rules["quotes"] and character != quote:
                    position = _string_end(source, position, character, rules, False)
                    continue
                if character == quote and bracket != "{":
                    position = _string_end(source, position, character, rules, False)
                    continue
                depth += (character == bracket) - (character == closing)
                position += 1
            continue
        if source[position] == "\\":
            position += 2
            continue
        if source.startswith(quote, position):
            return position + len(quote)
        if source[position] == "\n" and len(quote) == 1 and quote != "`":
            raise ValueError(f"unterminated string: {source[start:position]!r}")
        position += 1
    raise ValueError(f"unterminated string: {source[start:start + 40]!r}")


def tokenize(source: str, suffix: str) -> list[tuple[str, str]]:
    rules = LANGUAGES[suffix]
    tokens: list[tuple[str, str]] = []
    code_start = position = 0

    def emit(kind: str, start: int, end: int) -> None:
        nonlocal code_start
        if start > code_start:
            tokens.append(("code", source[code_start:start]))
        tokens.append((kind, source[start:end]))
        code_start = end

    while position < len(source):
        end = None
        kind = "comment"
        character = source[position]
        at_line_start = position == 0 or source[position - 1] == "\n"
        if any(source.startswith(mark, position) for mark in rules["line"]):
            newline = source.find("\n", position)
            end = len(source) if newline < 0 else newline
        elif rules["block"] and source.startswith("/*", position):
            end = source.index("*/", position + 2) + 2
        elif rules.get("ruby_block") and at_line_start and source.startswith("=begin", position):
            end = source.index("=end", position) + 4
        elif rules.get("triple") and source.startswith('"""', position):
            end = source.index('"""', position + 3) + 3
        elif character == rules.get("raw"):
            kind, end = "string", source.index(character, position + 1) + 1
        elif character in rules["quotes"]:
            prefix = source[max(position - 2, 0):position].lower()
            interpolated = True
            if suffix == ".py":
                interpolated = prefix.endswith("f")
            elif suffix == ".cs":
                interpolated = "$" in prefix
            elif suffix in (".js", ".ts"):
                interpolated = character == "`"
            kind = "string"
            end = _string_end(source, position, character, rules, interpolated)
        elif character == "'" and (match := CHAR_LITERAL.match(source, position)):
            # Not prose; skipped so that '"' does not open a string.
            position = match.end()
            continue
        if end is None:
            position += 1
            continue
        emit(kind, position, end)
        position = end
    if code_start < len(source):
        tokens.append(("code", source[code_start:]))
    return tokens


COMMENT_EDGE = re.compile(
    r'^(\s*(?:/\*\*?(?!/)|///?|\*(?!/)|#(?!!)|"""|=begin|=end)?[ \t]*)(.*?)([ \t]*(?:\*/|""")?\s*)$',
    re.S,
)
HEADER = re.compile(r"^(File|Created Time|Author|Authors|Reference)\s*:")
HAS_WORD = re.compile(r"[A-Za-z]{2}")


def split_units(kind: str, text: str) -> list[tuple[str, bool]]:
    """Split a comment or string into (piece, translatable) parts."""
    if kind == "string":
        quote = 3 if text.startswith('"""') else 1
        body = text[quote:-quote]
        # Escapes at the edges are layout, not prose.
        edge = re.match(r"^((?:\\[nt]|\s)*)(.*?)((?:\\[nt]|\s)*)$", body, re.S)
        lead, core, tail = edge.groups()
        return [(text[:quote] + lead, False), (core, bool(HAS_WORD.search(core))),
                (tail + text[-quote:], False)]
    parts: list[tuple[str, bool]] = []
    for line in text.splitlines(keepends=True):
        lead, core, tail = COMMENT_EDGE.match(line).groups()
        translatable = bool(HAS_WORD.search(core)) and not HEADER.match(core)
        parts += [(lead, False), (core, translatable), (tail, False)]
    return parts


PLACEHOLDER = re.compile(
    r"\$\{(?:[^{}]|\{[^{}]*\})*\}|\$\w+|#\{[^{}]*\}|\\\((?:[^()]|\([^()]*\))*\)"
    r"|\{[^{}]*\}|%[-\d.]*[a-z]|\\[nrt]"
)


def split_placeholders(text: str) -> list[tuple[str, bool]]:
    """Split a string body into (piece, is_placeholder) parts."""
    parts: list[tuple[str, bool]] = []
    position = 0
    for match in PLACEHOLDER.finditer(text):
        parts += [(text[position:match.start()], False), (match.group(), True)]
        position = match.end()
    return parts + [(text[position:], False)]


# Fenced blocks of a snippet file, and the program inside a PythonTutor link.
EMBEDDED = re.compile(
    r"^```(?P<language>\w+)[^\n]*\n(?P<fenced>.*?)^```"
    r"|(?<=pythontutor\.com/render\.html#code=)(?P<linked>[^&\s]+)",
    re.S | re.M,
)


def encode_link(code: str) -> str:
    return quote(code, safe=",")


def map_source(path: Path, source: str, translate) -> str:
    """Rewrite the comments and strings of a file with `translate(kind, text)`."""

    def run(code: str, suffix: str) -> str:
        return "".join(text if kind == "code" else translate(kind, text)
                       for kind, text in tokenize(code, suffix))

    if path.suffix != ".md":
        return run(source, path.suffix)

    def embedded(match: re.Match) -> str:
        if match["linked"]:
            code = unquote(match["linked"])
            if encode_link(code) != match["linked"]:
                raise ValueError(f"{path}: link does not survive re-encoding")
            return encode_link(run(code, ".py"))
        start = match.start("fenced") - match.start()
        end = match.end("fenced") - match.start()
        whole = match.group()
        return whole[:start] + run(match["fenced"], FENCE_LANGUAGES[match["language"]]) + whole[end:]

    return EMBEDDED.sub(embedded, source)
