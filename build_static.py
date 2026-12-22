"""Render every Flask route to static HTML in dist/.

Usage: python build_static.py
"""
import shutil
import sys
from pathlib import Path

from app import app

ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "static"
DIST = ROOT / "dist"


def page_paths():
    """Return the URL path of every page, or exit if one can't be static."""
    paths = []
    for rule in app.url_map.iter_rules():
        if rule.endpoint == "static":
            continue
        if rule.arguments:
            sys.exit(f"Can't build {rule.rule} ({rule.endpoint}): it takes URL parameters")
        if "GET" not in rule.methods:
            sys.exit(f"Can't build {rule.rule} ({rule.endpoint}): it doesn't accept GET")
        paths.append(rule.rule)
    return paths


def render(paths):
    """Return {URL path: HTML bytes}, or exit if a page isn't a 200."""
    client = app.test_client()
    pages = {}
    for path in paths:
        response = client.get(path)
        if response.status_code != 200:
            sys.exit(f"Can't build {path}: it returned {response.status_code}, not 200")
        pages[path] = response.data
    return pages


def skip_tailwind_source(folder, names):
    return ["src"] if Path(folder) == STATIC else []


def build():
    # Render first, so a failed build leaves the previous dist/ in place.
    pages = render(page_paths())

    if DIST.exists():
        shutil.rmtree(DIST)

    for path, html in pages.items():
        page = DIST / path.strip("/") / "index.html"
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_bytes(html)

    shutil.copytree(STATIC, DIST / "static", ignore=skip_tailwind_source)

    for file in sorted(DIST.rglob("*")):
        if file.is_file():
            print(f"{file.relative_to(ROOT)}  {file.stat().st_size:,} bytes")


if __name__ == "__main__":
    build()
