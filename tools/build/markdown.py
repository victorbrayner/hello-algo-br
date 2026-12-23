"""Turn the authored Markdown of one edition into the Markdown the site renders."""

import json
import re
from pathlib import Path
from urllib.parse import unquote

from codeblocks import LANGUAGES, Sources
from figure_descriptions import FigureDescriptions


def indent(text, width=4):
    return "\n".join(" " * width + line if line.strip() else "" for line in text.split("\n"))


def pad_of(line):
    return line[: len(line) - len(line.lstrip())]


def nav_entries(nav):
    """Flatten mkdocs nav into {path: (chapter number, section number, title)} and chapter children."""
    pages, children = {}, {}
    for item in nav:
        (label, value), = item.items()
        chapter = re.search(r"(\d+)\s*\.", label)
        if not chapter:
            continue
        index, sections = None, []
        for entry in value:
            if isinstance(entry, str):
                index = entry
                pages[entry] = (int(chapter.group(1)), None, label.split("&nbsp;")[-1].strip())
                continue
            (sub_label, path), = entry.items()
            number = re.match(r"\s*(\d+)\.(\d+)", sub_label)
            title = re.sub(r"^\s*\d+\.\d+\s*(&nbsp;)?\s*", "", sub_label)
            pages[path] = (int(number.group(1)), int(number.group(2)), title)
            sections.append((sub_label, path))
        if index:
            children[index] = sections
    return pages, children


class Edition:
    def __init__(self, root, codes_dir, links_file, locale, nav, icons=()):
        self.root = Path(root)  # the edition folder holding docs/ and codes/
        self.codes_dir = Path(codes_dir)
        self.sources = Sources(codes_dir)
        self.links = json.loads(Path(links_file).read_text(encoding="utf-8"))
        self.locale = locale
        self.pages, self.children = nav_entries(nav)
        self.counters = {}  # (kind, chapter) -> last number used
        self.icons = dict(zip(self.children, icons))
        self.descriptions = FigureDescriptions(self.root / "docs")

    # ---- PythonTutor ------------------------------------------------------

    def tutor_links(self, folder, chapter, page):
        """{key: url} from the '<!-- key -->\\nurl' pairs of a Markdown file."""
        path = self.codes_dir / folder / chapter / f"{page}.md"
        if not path.exists():
            return {}
        return dict(re.findall(r"<!-- (\[.*?) -->\n(https\S+)", path.read_text(encoding="utf-8")))

    def tutor_frame(self, url, title):
        query = dict(p.split("=", 1) for p in url.split("#", 1)[1].split("&") if "=" in p)
        query.pop("mode", None)
        height = min(549, 189 + 18 * len(unquote(query["code"]).rstrip("\n").split("\n")))

        def build(width, div_height):
            params = dict(query, codeDivWidth=str(width), codeDivHeight=str(div_height))
            body = "&".join(f"{k}={params[k]}" for k in sorted(params, key=str))
            return f"https://pythontutor.com/iframe-embed.html#{body}" + ("&" if url.endswith("&") else "")

        return (
            f'<div style="height: {height}px; width: 100%;"><iframe class="pythontutor-iframe" '
            f'title="{title}" src="{build(350, 472)}"> </iframe></div>\n'
            f'<div style="margin-top: 5px;"><a href="{build(600, 800)}" target="_blank" '
            f'rel="noopener noreferrer">{self.locale["full_screen"]}</a></div>'
        )

    # ---- code -------------------------------------------------------------

    def expand_src(self, block, chapter, page):
        specs = [line.strip() for line in block.split("\n") if line.strip()]
        parsed = [re.match(r"\[file\]\{(.*?)\}-(.*)", s).groups() for s in specs]
        stem = parsed[0][0]
        links = self.links.get(chapter, {})
        tabs = []
        for folder, label, ext, fence in LANGUAGES:
            wanted = []
            for spec, (_, default) in zip(specs, parsed):
                mapped = default if folder == "python" and spec not in links else None
                wanted += links.get(spec, {}).get(folder, [mapped] if mapped else [])
            if not wanted:
                continue
            result = self.sources.extract(folder, ext, chapter, stem, wanted)
            if result:
                name, code = result
                tabs.append(f'=== "{label}"\n\n' + indent(f'```{fence} title="{name}"\n{code}\n```'))
        out = "\n\n".join(tabs)
        tutors = self.tutor_links("pythontutor", chapter, stem)
        frames = [tutors[s] for s in specs if s in tutors]
        if frames:
            title = self.locale["tutor_title"]
            body = "\n".join(self.tutor_frame(url, title) for url in frames)
            out += f'\n\n??? pythontutor "{title}"\n\n' + indent(body)
        return out

    def expand_snippet(self, name, chapter, page):
        path = self.codes_dir / "snippets" / chapter / f"{page}.md"
        text = path.read_text(encoding="utf-8")
        section = re.search(
            rf"<!-- \[snippet\]\{{{re.escape(name)}\}} -->\n(.*?)(?=\n<!-- \[|\Z)", text, re.S
        ).group(1)
        labels = {fence: label for _, label, _, fence in LANGUAGES}
        tabs = []
        for match in re.finditer(r"^```(\w+)([^\n]*)\n(.*?)^```", section, re.S | re.M):
            fence, attrs, code = match.groups()
            tabs.append(f'=== "{labels[fence]}"\n\n' + indent(f"```{fence}{attrs}\n{code.rstrip()}\n```"))
        return "\n\n".join(tabs)

    def expand_tutor(self, match, chapter, page):
        links = self.tutor_links("snippets", chapter, page)
        url = links[f"[tutor]{{{match.group(2)}}}"]
        return f'??? pythontutor "{match.group(1)}"\n\n' + indent(self.tutor_frame(url, match.group(1)))

    # ---- numbering --------------------------------------------------------

    def next_number(self, kind, chapter):
        self.counters[(kind, chapter)] = self.counters.get((kind, chapter), 0) + 1
        return f"{chapter}-{self.counters[(kind, chapter)]}"

    def describe_figure(self, image, text_before, chapter_folder, label):
        """The screen-reader block for a figure, or None if it has no description."""
        data = self.descriptions.find(chapter_folder, image)
        if data is None:
            return None
        prose = re.sub(r"^[ \t]*```.*?^[ \t]*```", "", text_before, flags=re.S | re.M)
        headings = [len(h) for h in re.findall(r"^(#{1,5}) ", prose, re.M)]
        if headings and headings[-1] > 1:
            level = headings[-1] + 1
        else:  # before the first section: the same level as the page's top sections
            level = self.top_section_level
        return self.descriptions.block(data, level, label, self.locale)

    def number_floats(self, text, chapter, folder):
        """Caption figures and tables, then point "the figure below" at them."""
        items = []  # (start, end, replacement, kind, label)
        prose = re.sub(r"^[ \t]*```.*?^[ \t]*```", "", text, flags=re.S | re.M)
        self.top_section_level = min((len(h) for h in re.findall(r"^(#{2,5}) ", prose, re.M)), default=2)
        tab_group = re.compile(r'(?:^=== "<\d+>"\n(?:(?:    .*)?\n)+)+', re.M)
        image = r"!\[(?P<alt>[^\]\n]*)\]\((?P<src>[^)\s]+)\)(?P<attrs>\{[^}\n]*\})?"
        covered = []
        for m in tab_group.finditer(text):
            alt = re.search(image, m.group(0))
            if not alt:
                continue
            body = re.sub(image, self.animation_image, m.group(0)).rstrip("\n")
            items.append((m.start(), m.end(), body, "figure", alt.group("alt"), "", alt.group("src")))
            covered.append((m.start(), m.end()))
        for m in re.finditer(rf"^[ \t]*{image}[ \t]*$", text, re.M):
            if (
                any(a <= m.start() < b for a, b in covered)
                or "cover-image" in (m.group("attrs") or "")
                or "assets/covers/" in m.group("src")
            ):
                continue
            pad = m.group(0)[: len(m.group(0)) - len(m.group(0).lstrip())]
            body = pad + re.sub(image, self.animation_image, m.group(0).strip())
            items.append((m.start(), m.end(), body, "figure", m.group("alt"), pad, m.group("src")))
        for m in re.finditer(r"^([ \t]*)<p align=\"center\">\s*\S+ <id>\s*&nbsp;.*$", text, re.M):
            items.append((m.start(), m.end(), m.group(0), "table", None))

        items.sort(key=lambda item: item[0])
        output, cursor, labels = [], 0, {"figure": [], "table": []}
        blocks = {}  # placeholder -> description, inserted after phrases are rewritten
        for item in items:
            start, end, body, kind, alt = item[:5]
            label = self.locale[kind].format(n=self.next_number(kind, chapter))
            labels[kind].append((start, label))
            if kind == "table":
                body = re.sub(r"[^\s>]+ <id>", label, body)
                body = re.sub(r'(<p align="center">)\s*(.*?)\s*(</p>)', r"\1 \2 \3", body)
                table = re.compile(r"\n+((?:[ \t]*\|.*(?:\n|$))+)").match(text, end)
                if table:
                    pad = pad_of(body)
                    body += f'\n\n{pad}<div class="center-table" markdown>\n{table.group(1).rstrip()}\n{pad}</div>\n'
                    end = table.end()
            else:
                pad, image = item[5], item[6]
                tabs = item[2].startswith('=== "')
                body = f'{body}\n\n{pad}<p align="center"> {label} &nbsp; {alt} </p>'
                description = self.describe_figure(image, text[:start], folder, label)
                if description:
                    placeholder = f"<!--figure-description-{len(blocks)}-->"
                    blocks[placeholder] = description
                    body += f"\n\n{pad}{placeholder}"
                if tabs:
                    body += "\n"
            output.append(text[cursor:start])
            output.append(body)
            cursor = end
        output.append(text[cursor:])
        result = "".join(output)

        for pattern, template, kind, direction in self.locale["references"]:
            def repoint(match, kind=kind, template=template, offset=0 if direction > 0 else -1):
                # the first float of this kind that follows the sentence
                before = result[: match.start()]
                seen = len(re.findall(rf"<p align=\"center\">\s*{self.locale[kind].format(n=chapter)}-\d+", before))
                seen += offset  # 0: next float, -1: previous one
                if 0 <= seen < len(labels[kind]):
                    return template.format(ref=labels[kind][seen][1])
                return match.group(0)

            result = re.sub(pattern, repoint, result)
        for placeholder, description in blocks.items():
            result = result.replace(placeholder, description)
        return result

    @staticmethod
    def animation_image(match):
        return f'![{match["alt"]}]({match["src"]}){{ class="animation-figure" }}'

    # ---- headings ---------------------------------------------------------

    def number_headings(self, text, chapter, section):
        out, h2, h3, fenced = [], 0, 0, False
        for line in text.split("\n"):
            if line.lstrip().startswith("```"):
                fenced = not fenced
            m = None if fenced else re.match(r"(#{1,3}) (.*)", line)
            if m:
                level, title = len(m.group(1)), m.group(2)
                if level == 1:
                    prefix = (
                        self.locale["chapter"].format(n=chapter) if section is None else f"{chapter}.{section}"
                    )
                elif level == 2:
                    h2, h3 = h2 + 1, 0
                    prefix = f"{chapter}.{section}.{h2}"
                else:
                    h3 += 1
                    prefix = f"{h3}."
                line = f"{m.group(1)} {prefix} &nbsp; {title}"
                if level > 1 and "$" in title:  # keep math out of the sidebar
                    label = re.sub(r"\s*\$[^$]*\$", "", f"{prefix} &nbsp; {title}")
                    line += f' {{data-toc-label="{label}"}}'
            out.append(line)
        return "\n".join(out)

    # ---- pages ------------------------------------------------------------

    def render(self, path):
        """path is relative to docs/, with forward slashes."""
        text = (self.root / "docs" / path).read_text(encoding="utf-8")
        info = self.pages.get(path)
        if info is None:
            return text
        chapter, section, _ = info
        folder, page = path.split("/")[0], Path(path).stem

        text = self.number_headings(text, chapter, section)
        text = self.number_floats(text, chapter, folder)
        text = re.sub(
            r"^```src\n(.*?)\n```", lambda m: self.expand_src(m.group(1), folder, page), text, flags=re.S | re.M
        )
        text = re.sub(
            r"^```snippet\n(.*?)\n```",
            lambda m: self.expand_snippet(m.group(1).strip(), folder, page),
            text,
            flags=re.S | re.M,
        )
        text = re.sub(
            r'^\?\?\? pythontutor "(.*?)"\n\n    @tutor (\S+)',
            lambda m: self.expand_tutor(m, folder, page),
            text,
            flags=re.M,
        )

        meta = ["comments: true"]
        if path in self.children:
            meta.append(f"icon: {self.icons[path]}")
            text = re.sub(
                r"!\[([^\]]*)\]\((\.\./assets/covers/[^)]+)\)(\{[^}]*\})?",
                r'![\1](\2){ class="cover-image" }',
                text,
            )
            links = "\n".join(
                f"- [{label}]({Path(target).name})" for label, target in self.children[path]
            )
            text = text.rstrip("\n") + f"\n\n## {self.locale['in_this_chapter']}\n\n{links}\n"
        return "---\n" + "\n".join(meta) + "\n---\n\n" + text
