"""Cut functions and classes out of the demo sources for ```src blocks."""

import re
from pathlib import Path

# (directory, tab label, file extension, fence name), in the order shown on the site
LANGUAGES = [
    ("python", "Python", "py", "python"),
    ("cpp", "C++", "cpp", "cpp"),
    ("java", "Java", "java", "java"),
    ("csharp", "C#", "cs", "csharp"),
    ("go", "Go", "go", "go"),
    ("swift", "Swift", "swift", "swift"),
    ("javascript", "JS", "js", "javascript"),
    ("typescript", "TS", "ts", "typescript"),
    ("dart", "Dart", "dart", "dart"),
    ("rust", "Rust", "rs", "rust"),
    ("c", "C", "c", "c"),
    ("kotlin", "Kotlin", "kt", "kotlin"),
    ("ruby", "Ruby", "rb", "ruby"),
]

COMMENT = re.compile(r"^\s*(//|/\*|\*|#|@)")


def is_comment(lang, line):
    """Comment or decorator line. "#" starts a private member in JS and TS."""
    if lang in ("javascript", "typescript") and line.lstrip().startswith("#"):
        return False
    return bool(COMMENT.match(line))


def indent_of(line):
    return len(line) - len(line.lstrip(" "))


def definition_pattern(lang, name, is_class):
    n = re.escape(name)
    if lang == "rust-impl":
        return rf"^impl\b.*\b{n}\b"
    if is_class:
        if lang == "go":
            return rf"^\s*type\s+{n}\b"
        if lang == "rust":
            return rf"^\s*(pub\s+)?(struct|enum)\s+{n}\b"
        if lang == "c":
            # "typedef struct {" ... "} Name;" is resolved from its closing line
            return rf"^\s*(typedef\s+)?struct\s+{n}\b|^\}}\s*{n}\s*;"
        return rf"^\s*[\w\s]*\b(class|struct)\s+{n}\b"
    if lang in ("python", "ruby"):
        return rf"^\s*def\s+(self\.)?{n}[?!]?(?![\w])"
    if lang == "go":
        return rf"^\s*func\s+(\([^)]*\)\s*)?{n}\s*[\[(]"
    if lang == "swift":
        if name in ("init", "deinit", "subscript"):
            return rf"^\s*[\w\s@]*\b{n}\b\s*[?(\[{{<]"
        return rf"^\s*[\w\s@]*\bfunc\s+{n}\s*[(<]"
    if lang == "rust":
        return rf"^\s*[\w\s()]*\bfn\s+{n}\s*[(<]"
    if lang == "kotlin":
        if name == "constructor":
            return r"^\s*(constructor|init)\b"
        return rf"^\s*[\w\s]*\bfun\s+(<[^>]*>\s*)?{n}\s*\("
    if lang in ("javascript", "typescript"):
        return (
            rf"^\s*(export\s+)?((static|async|private|public|get|set|function)\s+)*"
            rf"[*#]?{n}\s*(<[^>]*>)?\s*\("
        )
    # C-like: an optional return type, then the name followed by "("
    return rf"^(?!\s*(return|else|new|if|while)\b)\s*([\w<>\[\],.?*&:~]+[\s*&]+)*[*&]?{n}\s*(<[^>]*>)?\("


def block_end(lines, start, lang):
    """Index of the last line of the definition that begins at `start`."""
    ind = indent_of(lines[start])
    last = start
    for i in range(start + 1, len(lines)):
        line = lines[i]
        if not line.strip():
            continue
        if indent_of(line) > ind:
            last = i
            continue
        stripped = line.strip()
        if lang == "python":
            # A signature split over several lines closes at the same indentation
            if stripped.startswith(")"):
                last = i
                continue
            return last
        if lang == "ruby":
            return i if re.match(r"end\b", stripped) else last
        if stripped.startswith(("}", ")")):
            last = i
            if stripped.rstrip().endswith("{"):
                continue
            return i
        if stripped == "{" or re.match(r"(public|private|protected)\s*:", stripped):
            last = i
            continue
        return last
    return last


def find_block(lines, lang, name, is_class, scope=None, constructor=False):
    """Return (first, last) line indexes, including the leading comments."""
    lo, hi = scope or (0, len(lines) - 1)
    pattern = re.compile(definition_pattern(lang, name, is_class))
    order = range(lo, hi + 1)
    if constructor:
        # Overloaded constructors: show the one that takes arguments
        order = sorted(order, key=lambda i: "()" in lines[i])
    for i in order:
        if not pattern.match(lines[i]) or is_comment(lang, lines[i]):
            continue
        start = i
        if lines[i].startswith("}"):  # C typedef: walk back to its opening line
            while start > 0 and not lines[start].startswith("typedef"):
                start -= 1
            end = i
        else:
            # A statement such as a forward declaration has no body
            if lines[i].rstrip().endswith(";") and "{" not in lines[i] and lang not in ("go", "swift", "kotlin"):
                if not (is_class and lang == "rust"):
                    continue
            end = block_end(lines, i, lang)
        return leading_comments(lines, lang, start), end
    return None


MODIFIERS = re.compile(r"^(\s*)(?:(?:public|private|protected|static)\s+)+")


def leading_comments(lines, lang, start):
    """First line of the comment block directly above the definition at `start`."""
    while start > 0 and lines[start - 1].strip() and is_comment(lang, lines[start - 1]):
        if lang == "python" and not lines[start - 1].lstrip().startswith("@"):
            break  # Python documents itself with docstrings
        start -= 1
        if re.match(r"\s*(/\*.*\*/|###.*###)\s*$", lines[start]):
            break
    return start


def strip_modifiers(block):
    """Drop access modifiers from declarations; they only serve the demo harness."""
    return "\n".join(
        line if line.rstrip().endswith(";") else MODIFIERS.sub(r"\1", line) for line in block.split("\n")
    )


def dedent(block):
    width = min(indent_of(line) for line in block if line.strip())
    return [line[width:] if line.strip() else "" for line in block]


def related_definitions(lines, lang, name, after):
    """Go, Rust and C keep methods outside the type: collect the spans that follow it."""
    n = re.escape(name)
    pattern = re.compile(
        {
            "go": rf"^func\s+(\(\s*\w+\s+\*?{n}(\[[^\]]*\])?\s*\)|(?i:new{n})\b)",
            "rust": rf"^impl\b.*\b{n}\b",
            "c": rf"^(?=\w)(?!typedef)[\w\s*]+\(.*\b{n}\b|^(?=\w)[\w\s*]+\b(new|del|free)(?i:{n})\s*\(",
        }[lang]
    )
    spans, i = [], after + 1
    while i < len(lines):
        prototype = lang == "c" and lines[i].rstrip().endswith(";")
        if pattern.match(lines[i]) and not prototype and not is_comment(lang, lines[i]):
            start, end = i, block_end(lines, i, lang)
            spans.append((leading_comments(lines, lang, start), end, start))
            i = end
        i += 1
    # In C, a forward declaration reserves the place of the function in the listing
    declared = {line.rstrip(" ;"): at for at, line in enumerate(lines) if lang == "c" and line[:1].isalpha() and line.rstrip().endswith(");")}
    first = min((span[2] for span in spans), default=0)

    def position(span):  # declarations above the first function are only headers
        at = declared.get(lines[span[2]].rstrip(" {"), 0)
        return at if at > first else span[2]

    spans.sort(key=position)
    return [span[:2] for span in spans]


class Sources:
    def __init__(self, codes_dir):
        self.codes_dir = Path(codes_dir)
        self.cache = {}

    def lines(self, lang, pattern):
        key = (lang, pattern)
        if key not in self.cache:
            matches = sorted((self.codes_dir / lang).glob(pattern))
            self.cache[key] = (
                (matches[0].name, matches[0].read_text(encoding="utf-8").expandtabs(4).split("\n")) if matches else None
            )
        return self.cache[key]

    def extract(self, lang, ext, chapter, stem, specs):
        """specs: "[class]{X}-[func]{y}", optionally prefixed by "[file]{path}-" to
        read another file. Returns (file name, code)."""
        title, blocks = None, []
        for spec in specs:
            other = re.match(r"\[file\]\{(.*?)\}-", spec)
            found = self.lines(lang, f"**/{other.group(1)}" if other else f"**/{chapter}/{stem}.{ext}")
            if not found:
                return None
            name, lines = found
            title = f"{stem}.{ext}"
            cls, func = re.search(r"\[class\]\{(.*?)\}-\[func\]\{(.*?)\}", spec).groups()
            if cls and not func:
                span = find_block(lines, lang, cls, True) or find_block(lines, lang, cls, False)
            else:
                # Methods live inside the class except in Go, Rust and C
                scope = find_block(lines, lang, cls, True) if cls and lang not in ("go", "rust", "c") else None
                if cls and lang == "go":  # several types may share a method name
                    receiver = re.compile(rf"^func\s+\(\s*\w+\s+\*?{cls}(\[[^\]]*\])?\s*\)\s*{func}\b")
                    at = next((i for i, line in enumerate(lines) if receiver.match(line)), None)
                    scope = None if at is None else (at, at)
                if cls and lang == "rust":
                    scope = find_block(lines, "rust-impl", cls, True)
                span = find_block(lines, lang, func, False, scope, constructor=func == cls)
            if not span:
                raise LookupError(f"{lang}/{chapter}/{name}: cannot find {spec}")
            block = "\n".join(dedent(lines[span[0] : span[1] + 1])).rstrip()
            if cls and not func and lang in ("go", "rust", "c"):
                for first, last in related_definitions(lines, lang, cls, span[1]):
                    block += "\n\n" + "\n".join(dedent(lines[first : last + 1])).rstrip()
            if cls and not func:  # keep member visibility inside a whole type
                lines_ = block.split("\n")
                first = next(i for i, line in enumerate(lines_) if not is_comment(lang, line))
                lines_[first] = re.sub(r"\bprivate\s+", "", strip_modifiers(lines_[first]))
                block = "\n".join(lines_)
            else:
                block = strip_modifiers(block)
            blocks.append(block)
        return title, "\n\n".join(blocks)
