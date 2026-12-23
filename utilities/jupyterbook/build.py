#!/usr/bin/env python3
"""Build the BJC Jupyter Books into one website.

    python utilities/jupyterbook/build.py                  # build everything into _site/
    python utilities/jupyterbook/build.py --only csp       # one book
    python utilities/jupyterbook/build.py --serve          # build, then preview locally

Each book in ``books/`` is its own Jupyter Book 2 project and has to be told
the URL it will be served from. This script builds them one at a time with the
right settings and assembles the result:

    _site/
      index.html            a redirect to courses/
      courses/index.html    the list of courses
      courses/<book>/...    one built book per folder
      prog/...              the Snap! projects the books open
      cur/..., topic/...    redirects from every legacy llab URL (--no-redirects to skip)

``--courses-url`` is the address the ``courses/`` folder will have once it is
published. It defaults to the production URL in courses.yml; for a fork on
GitHub Pages pass e.g. ``--courses-url https://USER.github.io/bjc-r/courses``.
"""

from __future__ import annotations

import argparse
import functools
import html
import http.server
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))

from slugs import page_slug  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
BOOKS = REPO / 'books'

# Marks the pages this script writes, so a rebuild can replace them without
# ever touching a real page.
REDIRECT_MARKER = '<!-- bjc-redirect -->'

REDIRECT_PAGE = """<!DOCTYPE html>
<!-- bjc-redirect -->
<html lang="en">
<head>
<meta charset="utf-8">
<title>This page has moved</title>
<link rel="canonical" href="{url}">
<meta http-equiv="refresh" content="0; url={url}">
<script>location.replace({json_url} + location.hash);</script>
</head>
<body><p>This page has moved to <a href="{url}">{url}</a>.</p></body>
</html>
"""

# llab loaded every unit through one page, topic.html?topic=<file>, so the
# redirect for it has to look at the query string.
TOPIC_REDIRECT_PAGE = """<!DOCTYPE html>
<!-- bjc-redirect -->
<html lang="en">
<head>
<meta charset="utf-8">
<title>This page has moved</title>
<script>
var units = {units};
var topic = new URLSearchParams(location.search).get('topic') || '';
location.replace(units[topic] || {fallback});
</script>
</head>
<body><p>BJC has moved to <a href="{fallback_url}">{fallback_url}</a>.</p></body>
</html>
"""

LANDING_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Beauty and Joy of Computing</title>
<style>
  body {{ margin: 0; font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; color: #1a1a1a; }}
  header {{ padding: 2rem 1rem; background: #1b2a49; color: #fff; text-align: center; }}
  header h1 {{ margin: 0 0 .25rem; font-size: 2rem; }}
  main {{ max-width: 56rem; margin: 2rem auto; padding: 0 1rem; display: grid; gap: 1rem;
          grid-template-columns: repeat(auto-fit, minmax(17rem, 1fr)); }}
  section {{ padding: 1.25rem; border: 1px solid #c9d1dc; border-radius: .5rem; }}
  section h2 {{ margin: 0 0 .5rem; font-size: 1.2rem; }}
  section p {{ margin: 0 0 .75rem; }}
  a {{ color: #0b57d0; }}
  ul {{ margin: 0; padding-left: 1.2rem; }}
</style>
</head>
<body>
<header>
  <h1>The Beauty and Joy of Computing</h1>
  <p>Curricula from the University of California, Berkeley and Education Development Center</p>
</header>
<main>
{sections}
</main>
</body>
</html>
"""


def load_manifest() -> dict:
    return yaml.safe_load((Path(__file__).parent / 'courses.yml').read_text())


def build_book(book: dict, courses_url: str, assets_url: str, args) -> Path:
    """Run Jupyter Book for one book and return the folder of built HTML."""
    book_dir = BOOKS / book['id']
    env = dict(os.environ)
    env['BASE_URL'] = f'{urlparse(courses_url).path.rstrip("/")}/{book["id"]}'
    env['BJC_COURSES_URL'] = courses_url
    env['BJC_ASSETS_URL'] = assets_url
    if args.dev_notes:
        env['BJC_DEV_NOTES'] = '1'
    command = ['jupyter', 'book', 'build', '--html'] + (['--strict'] if args.strict else [])
    print(f'==> {book["id"]}: {" ".join(command)}  (BASE_URL={env["BASE_URL"]})', flush=True)
    # A previous build's pages would otherwise linger after a page is removed.
    shutil.rmtree(book_dir / '_build' / 'html', ignore_errors=True)
    result = subprocess.run(command, cwd=book_dir, env=env)
    built = book_dir / '_build' / 'html'
    if result.returncode != 0 or not (built / 'index.html').exists():
        raise SystemExit(f'{book["id"]}: the build failed')
    check_urls(book, built)
    return built


def check_urls(book: dict, built: Path) -> None:
    """Every page must land on the URL the converter predicted (slugs.py),
    because links between books and the legacy redirects are written from
    that prediction."""
    config = yaml.safe_load((BOOKS / book['id'] / 'myst.yml').read_text())
    missing = []

    def visit(entries):
        for entry in entries:
            if 'file' in entry:
                slug = page_slug(entry['file'])
                if not (built / slug / 'index.html').exists():
                    missing.append(f'{entry["file"]} -> /{slug}')
            visit(entry.get('children', []))

    visit(config['project']['toc'])
    if missing:
        raise SystemExit(f'{book["id"]}: pages are not at their expected URLs:\n  ' + '\n  '.join(missing))


def write_landing_page(manifest: dict, courses_dir: Path) -> None:
    sections = []
    for course_id, course_title in manifest['courses'].items():
        books = [book for book in manifest['books'] if book['course'] == course_id]
        links = ''.join(
            f'<li><a href="{book["id"]}/" lang="{book["language"]}">{html.escape(book["title"])}</a></li>'
            for book in books)
        description = html.escape(books[0]['description']) if books else ''
        sections.append(f'<section>\n<h2>{html.escape(course_title)}</h2>\n<p>{description}</p>\n'
                        f'<ul>{links}</ul>\n</section>')
    (courses_dir / 'index.html').write_text(LANDING_PAGE.format(sections='\n'.join(sections)), encoding='utf-8')


def is_real_page(target: Path) -> bool:
    return target.exists() and REDIRECT_MARKER not in target.read_text(encoding='utf-8', errors='replace')[:200]


def write_redirects(out: Path, courses_path: str) -> int:
    """Leave a redirect at the old address of every page that was converted."""
    urls = json.loads((BOOKS / 'legacy-urls.json').read_text())
    units = {}
    count = 0
    for legacy, new in urls.items():
        url = f'{courses_path}/{new}'
        if legacy.endswith('.topic'):
            units[legacy.removeprefix('topic/')] = url
            continue
        target = out / legacy
        if is_real_page(target):
            continue  # never replace a legacy page that is still there
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(REDIRECT_PAGE.format(url=html.escape(url), json_url=json.dumps(url)), encoding='utf-8')
        count += 1
    fallback = f'{courses_path}/'
    page = TOPIC_REDIRECT_PAGE.format(units=json.dumps(units, indent=1), fallback=json.dumps(fallback),
                                      fallback_url=html.escape(fallback))
    for launcher in ('topic/topic.html', 'topic/topic.es.html', 'llab/html/topic.html'):
        target = out / launcher
        if not is_real_page(target):
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(page, encoding='utf-8')
            count += 1
    return count


def copy_snap_projects(out: Path) -> int:
    """Copy the Snap! projects that `snap:` links open; Snap! fetches them by URL."""
    projects = set()
    for page in BOOKS.glob('*/**/*.md'):
        if '_build' in page.parts:
            continue
        projects.update(re.findall(r'\(<?snap:([^)&>\s]+)', page.read_text(encoding='utf-8')))
    for project in sorted(projects):
        source, target = REPO / project, out / project
        if source.is_file() and source.resolve() != target.resolve():
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
    return len(projects)


def serve(out: Path, mount: str, port: int) -> None:
    """Serve OUT at the path it will have in production, e.g. /bjc-r/."""
    mount = mount.rstrip('/')

    class Handler(http.server.SimpleHTTPRequestHandler):
        def translate_path(self, path):
            if mount and path.startswith(mount):
                path = path[len(mount):] or '/'
            return super().translate_path(path)

        def do_GET(self):
            if mount and not self.path.startswith(mount):
                self.send_response(302)
                self.send_header('Location', f'{mount}/')
                self.end_headers()
                return
            super().do_GET()

        def log_message(self, *args):
            pass

    handler = functools.partial(Handler, directory=str(out))
    with http.server.ThreadingHTTPServer(('127.0.0.1', port), handler) as server:
        print(f'\nServing {out} at http://localhost:{port}{mount}/  (Control-C to stop)', flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


def main() -> None:
    manifest = load_manifest()
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--only', action='append', help='build just this book (repeatable)')
    parser.add_argument('--out', default=str(REPO / '_site'), help='folder to assemble the site in (default: _site)')
    parser.add_argument('--courses-url', default=None,
                        help=f'public URL of the courses/ folder (default: {manifest["site"]["courses_url"]})')
    parser.add_argument('--assets-url', default=None,
                        help='public URL of the folder that holds prog/ (default: the parent of --courses-url)')
    parser.add_argument('--serve', nargs='?', type=int, const=8000, metavar='PORT',
                        help='preview the site on localhost when the build is done (default port 8000)')
    parser.add_argument('--no-redirects', action='store_true', help='do not write redirects from legacy URLs')
    parser.add_argument('--strict', action='store_true', help='fail on Jupyter Book warnings')
    parser.add_argument('--dev-notes', action='store_true',
                        help='include notes for authors (todo, comment, standards)')
    args = parser.parse_args()

    courses_url = (args.courses_url or manifest['site']['courses_url']).rstrip('/')
    if args.serve and not args.courses_url:
        # Links between books are absolute, so a preview needs them local too.
        courses_url = f'http://localhost:{args.serve}{urlparse(courses_url).path}'
    assets_url = (args.assets_url or courses_url.rsplit('/', 1)[0]).rstrip('/')
    courses_path = urlparse(courses_url).path.rstrip('/')
    mount, _, courses_folder = courses_path.rpartition('/')

    out = Path(args.out).resolve()
    courses_dir = out / courses_folder
    courses_dir.mkdir(parents=True, exist_ok=True)
    books = [book for book in manifest['books'] if not args.only or book['id'] in args.only]
    for book in books:
        built = build_book(book, courses_url, assets_url, args)
        target = courses_dir / book['id']
        shutil.rmtree(target, ignore_errors=True)
        shutil.copytree(built, target)

    write_landing_page(manifest, courses_dir)
    if out != REPO:
        (out / 'index.html').write_text(
            REDIRECT_PAGE.format(url=f'{courses_path}/', json_url=json.dumps(f'{courses_path}/')), encoding='utf-8')
    print(f'\nBuilt {len(books)} book(s) into {courses_dir}')
    print(f'Copied {copy_snap_projects(out)} Snap! projects')
    if not args.no_redirects and out != REPO:
        print(f'Wrote {write_redirects(out, courses_path)} redirects from legacy URLs')
    if args.serve:
        serve(out, mount, args.serve)


if __name__ == '__main__':
    main()
