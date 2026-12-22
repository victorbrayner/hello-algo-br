"""Generate the site sources of one edition.

    python tools/build/build.py en            # writes build/en/
    zensical build -f build/en/mkdocs.yml     # writes build/en/site/
"""

import argparse
import re
import shutil
import time
import tomllib
from pathlib import Path

import yaml

import homepage
from figures import write_dark_variants
from locales import LOCALES
from markdown import Edition

REPO = Path(__file__).resolve().parents[2]


HOMEPAGE_META = """---
template: home.html
comments: false
search:
  exclude: true
hide:
  - footer
  - toc
  - edit
  - navigation
---
"""


def merge(base, override):
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(base.get(key), dict):
            merge(base[key], value)
        else:
            base[key] = value
    return base


def load_config(path):
    """Read a mkdocs.yml, following INHERIT."""
    config = yaml.safe_load(path.read_text(encoding="utf-8"))
    parent = config.pop("INHERIT", None)
    return merge(load_config(path.parent / parent), config) if parent else config


def remove_tree(path):
    """rmtree that tolerates the brief file locks Windows scanners take."""
    for attempt in range(5):
        try:
            return shutil.rmtree(path)
        except PermissionError:
            time.sleep(2 * (attempt + 1))
    shutil.rmtree(path)


def add_theme(source, out, config):
    """Copy the theme overrides into the output and write its mkdocs.yml."""
    overrides, docs = source / "overrides", out / "docs"
    shutil.copytree(overrides / "partials", out / "overrides" / "partials")
    for name in ("main.html", "404.html"):
        shutil.copy(overrides / name, out / "overrides" / name)
    shutil.copy(Path(__file__).parent / "static" / "home.html", out / "overrides" / "home.html")
    shutil.copytree(overrides / "assets", docs / "assets", dirs_exist_ok=True)
    for folder in ("stylesheets", "javascripts"):
        shutil.copytree(overrides / "zensical" / folder, docs / folder, dirs_exist_ok=True)
    shutil.copytree(overrides / "stylesheets", docs / "stylesheets", dirs_exist_ok=True)
    shutil.copy(overrides / "javascripts" / "mathjax.js", docs / "javascripts")
    shutil.copy(Path(__file__).parent / "static" / "figure-theme.js", docs / "javascripts")

    extra = tomllib.loads((overrides / "zensical" / "zensical.toml").read_text(encoding="utf-8"))["project"]
    config["theme"]["custom_dir"] = "overrides"
    config["theme"]["features"] = extra["theme"]["features"]
    config["extra_css"] = extra["extra_css"]
    config["extra_javascript"] = extra["extra_javascript"] + ["javascripts/figure-theme.js"]
    (out / "mkdocs.yml").write_text(
        yaml.safe_dump(config, allow_unicode=True, sort_keys=False), encoding="utf-8", newline="\n"
    )


def build_pages(source, lang, out, site_url=None):
    """source is the repository (or a snapshot of it) holding the editions."""
    root = source if lang == "zh" else source / lang
    config_path = root / "mkdocs.yml"
    config = load_config(config_path)
    icons = re.findall(r"#\s*\[icon: ([\w/-]+)\]", config_path.read_text(encoding="utf-8"))
    edition = Edition(
        root, root / "codes", source / "codes" / "code_links.json", LOCALES[lang], config["nav"], icons
    )

    docs = out / "docs"
    if out.exists():
        remove_tree(out)
    shutil.copytree(root / "docs", docs, ignore=shutil.ignore_patterns("*.a11y.json"))

    # Reading order matters: figure and table numbers run through each chapter
    ordered = list(edition.pages) + [
        p.relative_to(root / "docs").as_posix() for p in sorted((root / "docs").rglob("*.md"))
    ]
    for path in dict.fromkeys(ordered):
        (docs / path).write_text(edition.render(path), encoding="utf-8", newline="\n")
    # docs/index.md is only a plain fallback; the real homepage comes from a template
    html = homepage.render(source, lang, docs)
    (docs / "index.md").write_text(HOMEPAGE_META + html + "\n", encoding="utf-8", newline="\n")
    (docs / "index.html").unlink(missing_ok=True)
    write_dark_variants(docs)
    # Each build is a single-language site at the root of its own domain
    config["site_url"] = site_url or "http://localhost:8000/"
    for entry in config["extra"].get("alternate", []):
        if entry["lang"].lower() == config["theme"]["language"].lower():
            entry["link"] = "/"
        elif entry["link"].startswith("/"):
            entry["link"] = "https://www.hello-algo.com" + entry["link"]
    add_theme(source, out, config)
    return config


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lang", choices=sorted(LOCALES))
    parser.add_argument("--source", type=Path, default=REPO)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--site-url", help="public address of the site")
    args = parser.parse_args()
    out = args.out or REPO / "build" / args.lang
    build_pages(args.source.resolve(), args.lang, out.resolve(), args.site_url)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
