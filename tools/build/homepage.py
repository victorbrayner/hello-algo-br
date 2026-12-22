"""Render the animated homepage from overrides/homepage for one language."""

import json
import shutil
from pathlib import Path
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from markupsafe import escape

BASE = "assets/home"


def render(source, lang, docs):
    """Write the homepage's assets under docs/ and return its HTML."""
    home = source / "overrides" / "homepage"
    data = json.loads((home / "assets.json").read_text(encoding="utf-8"))
    locale_file = home / "locales" / f"{lang}.json"
    locale = json.loads(locale_file.read_text(encoding="utf-8"))
    assets = data["assets"]
    target = docs / BASE
    shutil.copytree(source / "overrides" / "javascripts", target / "javascripts")
    shutil.copy(source / "overrides" / "stylesheets" / "hero-motion.css", target)

    # hero-surfaces.js imports a catalog of the planet textures
    catalog = {
        name: {"full": "./hero-textures/" + Path(texture["source"]).name}
        for name, texture in data["textures"].items()
    }
    (target / "javascripts" / "hero-assets.js").write_text(
        f"export const textureCatalog = {json.dumps(catalog)};\n", encoding="utf-8", newline="\n"
    )

    def asset_url(key):
        origin = source / assets[key]["source"]
        name = f"{key}{origin.suffix}"
        (target / "media").mkdir(parents=True, exist_ok=True)
        shutil.copy(origin, target / "media" / name)
        return f"{BASE}/media/{name}"

    def runtime(name):
        return f"{BASE}/{name}" if name.endswith(".css") else f"{BASE}/javascripts/{name}"

    def image(key, deferred=False):
        size = f'width="{assets[key]["width"]}" height="{assets[key]["height"]}"'
        return f'{"data-home-src" if deferred else "src"}="{escape(asset_url(key))}" {size}'

    def hero_image(key):
        width, height = assets[key]["width"], assets[key]["height"]
        size = f'data-hero-asset="{key}" data-source-width="{width}" data-source-height="{height}" width="{width}" height="{height}"'
        if key.startswith("chapter_"):  # drawn by WebGL; the image is only a fallback
            return f'{size} data-hero-fallback="{asset_url(key)}"'
        return f'{size} src="{asset_url(key)}"'

    env = Environment(loader=FileSystemLoader(home))
    return env.get_template("index.html.j2").render(
        locale=locale,
        objects=data["objects"],
        assets=assets,
        runtime=runtime,
        asset_url=asset_url,
        image=image,
        hero_image=hero_image,
        poster_url=lambda key: "",
    )
