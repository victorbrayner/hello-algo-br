"""Text alternatives for figures, read from the `*.a11y.json` files beside them.

Each figure gets a block that only screen readers see. In a step-by-step figure
the block also carries, per step, the sentences that animation_player.js
announces when the reader moves between steps.
"""

import html
import json
import re
from pathlib import PurePosixPath


def escape(value):
    return html.escape(" ".join(str(value).split()), quote=True)


class FigureDescriptions:
    def __init__(self, docs):
        self.docs = docs
        self.by_image = {}  # image path without extension -> description data
        for path in sorted(docs.rglob("*.a11y.json")):
            data = json.loads(path.read_text(encoding="utf-8"))
            # A file may describe two figures: an overview and, apart, its step-by-step version
            overview = [f for f in data["frames"] if f.get("kind") == "overview"]
            steps = [f for f in data["frames"] if f.get("kind") != "overview"]
            for frames, part in ((overview, "overview_title"), (steps, "steps_title" if overview else None)):
                for frame in frames:
                    image = str(PurePosixPath(frame["book_path"]).with_suffix(""))
                    self.by_image[image] = dict(data, frames=frames, part=part)

    def find(self, chapter, src):
        """`src` is the image path as written in a page of `chapter`."""
        return self.by_image.get(str(PurePosixPath(chapter, src).with_suffix("")))

    def block(self, data, level, label, locale):
        title = data["title"]
        if data["part"]:
            title = locale[data["part"]].format(title=title)
        parts = [f"<h{level}>{escape(locale['description_of'].format(figure=label, title=title))}</h{level}>"]
        parts += [paragraph(text) for text in [data.get("summary"), *data.get("context", []), *data.get("description", [])] if text]

        tables = data.get("tables", [])
        inputs = set(data.get("input_tables", []))
        frames = data["frames"]
        parts += [table(t) for i, t in enumerate(tables) if i in inputs]
        others = [table(t) for i, t in enumerate(tables) if i not in inputs]
        if len(frames) == 1:
            own = [paragraph(frames[0]["explanation"])] + [table(t) for t in frames[0].get("state_tables", [])]
            # Tables come first, unless the explanation introduces one that follows it
            introduces = re.search(locale["introduces_table"], frames[0]["explanation"])
            parts += own + others if introduces else others + own
        else:
            steps = [self.step(i, frame, data, len(frames), locale) for i, frame in enumerate(frames)]
            parts += [f"<ol>{''.join(steps)}</ol>"] + others
        if data.get("result"):
            parts.append(paragraph(data["result"]))
        return f'<div class="ha-sr-only figure-description" data-search-exclude>{"".join(parts)}</div>'

    @staticmethod
    def step(index, frame, data, total, locale):
        # Some titles already start with "Step 1:"; the list and the labels number the steps themselves
        title = re.sub(locale["step_prefix"], "", frame["title"])
        name = locale["step_label"].format(n=index + 1, title=title)
        alt = locale["step_alt"].format(figure=data["title"], n=index + 1, total=total, title=title)
        attributes = {
            "data-step-label": name,
            "data-step-alt": alt,
            "data-a11y-forward": frame.get("announcement", ""),
            "data-a11y-state": frame.get("key_state", ""),
        }
        attributes = "".join(f' {key}="{escape(value)}"' for key, value in attributes.items() if value)
        body = f"<p><strong>{escape(title)}</strong></p>{paragraph(frame['explanation'])}"
        body += "".join(table(t) for t in frame.get("state_tables", []))
        return f"<li{attributes}>{body}</li>"


def paragraph(text):
    return f"<p>{escape(text)}</p>"


def table(data):
    header = "".join(f'<th scope="col">{escape(cell)}</th>' for cell in data["headers"])
    rows = []
    for row in data["rows"]:
        cells = "".join(
            f'<th scope="row">{escape(cell)}</th>' if i == data.get("row_header") else f"<td>{escape(cell)}</td>"
            for i, cell in enumerate(row)
        )
        rows.append(f"<tr>{cells}</tr>")
    return (
        f"<table><caption>{escape(data['caption'])}</caption>"
        f"<thead><tr>{header}</tr></thead><tbody>{''.join(rows)}</tbody></table>"
    )
