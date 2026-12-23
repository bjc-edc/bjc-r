"""Predict the URL MyST gives a page.

Jupyter Book 2 (mystmd) derives a page's URL from its file path, not from
anything in the file: with ``site.options.folders: true`` each folder and the
file name are turned into a "slug" and joined with ``/``. Slugging drops a
leading enumeration (``1-introduction`` becomes ``introduction``), lowercases,
replaces anything that is not ``[a-z0-9-]`` with ``-`` and cuts the result at
50 characters.

The converter needs those URLs ahead of time for links between books and for
the legacy-URL redirect map, so this module mirrors ``createSlug`` and
``fileInfo`` from myst-cli (``utils/fileInfo.js``). build.py checks the
prediction against every build, so a change in MyST cannot go unnoticed.
"""

from __future__ import annotations

import re

MAX_SLUG_LENGTH = 50


def _remove_leading_enumeration(name: str) -> str:
    # Years (2024-notes) and 5-digit numbers are kept as they are.
    if re.match(r'^([12][0-9]{3})([^0-9])?', name) or re.match(r'^[0-9]{5}', name):
        return name
    removed = re.sub(r'^[0-9_.-]+', '', name)
    return removed or name


def create_slug(name: str) -> str:
    """The slug MyST makes from one path segment (a folder or a file stem)."""
    text = _remove_leading_enumeration(name).replace('&', ' and ').lower()
    text = re.sub(r'[^a-z0-9-]', '-', text)
    text = re.sub(r'-+', '-', text).strip('-')
    return text[:MAX_SLUG_LENGTH]


def page_slug(md_path: str) -> str:
    """The site-relative URL path for a Markdown file path in a book.

    ``1-introduction/2-gossip-and-greet/5-if-else.md`` gives
    ``introduction/gossip-and-greet/if-else``. A folder's ``index.md`` is the
    landing page for the folder, so ``1-introduction/index.md`` gives
    ``introduction``, and the book's own ``index.md`` gives ``''``.
    """
    parts = md_path.split('/')
    stem = re.sub(r'\.(md|ipynb)$', '', parts[-1])
    slugs = [create_slug(folder) for folder in parts[:-1]]
    if stem == 'index':
        return '/'.join(slugs)
    return '/'.join(slugs + [create_slug(stem)])


def find_collisions(md_paths: list[str]) -> dict[str, list[str]]:
    """Slugs that more than one file would claim, mapped to those files.

    MyST resolves a collision by appending ``-1``, ``-2``... in table of
    contents order, which makes the URL depend on page order. The converter
    treats a collision as an error instead.
    """
    seen: dict[str, list[str]] = {}
    for path in md_paths:
        seen.setdefault(page_slug(path), []).append(path)
    return {slug: paths for slug, paths in seen.items() if len(paths) > 1}
