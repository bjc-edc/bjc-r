#!/usr/bin/env python3
"""Generate the Jupyter Book 2 sources in ``books/`` from the llab site.

    python utilities/jupyterbook/convert.py            # every book
    python utilities/jupyterbook/convert.py --only csp # one book

``courses.yml`` (next to this file) lists the books. For each one this script
reads the llab course page, follows it to the ``.topic`` files and from those
to the curriculum pages, and writes:

* ``books/<book>/index.md`` from the course page,
* one unit page per ``.topic`` file,
* one Markdown page per curriculum page (see html2myst.py),
* ``books/<book>/myst.yml`` with the table of contents, and
* ``books/legacy-urls.json``, the old path of every page and its new URL.

Pages a book links to but that are in no topic file are still converted; they
are listed as ``hidden`` in the table of contents. Running the script again
replaces the generated files, so until the legacy pages are retired they can
keep being edited and re-converted.
"""

from __future__ import annotations

import argparse
import json
import posixpath
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

import yaml
from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parent))

from html2myst import DEV_DIRECTIVES, HtmlToMyst, PageContext  # noqa: E402
from slugs import find_collisions, page_slug  # noqa: E402
from topics import Topic, parse_topic, topic_to_html  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
BOOKS_DIR = 'books'
TOPIC_LAUNCHERS = {'topic/topic.html', 'topic/topic.es.html', 'llab/html/topic.html', 'llab/html/topic.es.html'}
PAGE_SUFFIX = re.compile(r'(\.es)?\.html$')
NAV_LABELS = {'en': ('Units', 'More'), 'es': ('Unidades', 'Más')}


def read(path: str) -> str:
    return (REPO / path).read_text(encoding='utf-8', errors='replace')


def exists(path: str) -> bool:
    return bool(path) and (REPO / path).is_file()


def parse_html(text: str) -> BeautifulSoup:
    # html5lib repairs broken markup the way browsers do, which matters for
    # hand-written pages: what it builds is what readers have been seeing.
    return BeautifulSoup(text, 'html5lib')


def anchor_label(name: str) -> str:
    return re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')


def plain(html_text: str) -> str:
    """The text of a snippet of HTML, for titles in the table of contents."""
    html_text = re.sub(r'<span class="snap">\s*snap\s*</span>', 'Snap!', html_text, flags=re.I)
    return re.sub(r'\s+', ' ', parse_html(html_text).get_text()).strip()


@dataclass
class Page:
    key: str  # the legacy path this page is made from
    book: 'Book'
    md: str  # path of the Markdown file inside the book
    kind: str  # 'course', 'unit' or 'page'
    topic: Topic | None = None
    hidden: bool = False
    title: str = ''  # filled in when the page is converted

    @property
    def slug(self) -> str:
        return page_slug(self.md)


@dataclass
class Book:
    id: str
    course: str
    language: str
    title: str
    short_title: str
    description: str
    source: str
    roots: list[dict]
    toc: list[dict] = field(default_factory=list)
    pages: list[Page] = field(default_factory=list)

    def md_path(self, legacy: str) -> str | None:
        """Where a legacy page goes in this book, if it belongs here."""
        if (legacy.endswith('.es.html')) != (self.language == 'es'):
            return None
        best = None
        for root in self.roots:
            if legacy.startswith(root['from']) and (best is None or len(root['from']) > len(best['from'])):
                best = root
        if best is None:
            return None
        return PAGE_SUFFIX.sub('.md', best['to'] + legacy[len(best['from']):]) if best['from'].endswith('/') \
            else PAGE_SUFFIX.sub('.md', best['to'])

    def root_length(self, legacy: str) -> int:
        return max((len(root['from']) for root in self.roots if legacy.startswith(root['from'])), default=-1)


@dataclass
class Ref:
    """A legacy ``href`` or ``src``, sorted out."""

    kind: str  # 'external', 'topic', 'path', 'fragment' or 'none'
    value: str = ''
    fragment: str = ''
    query: str = ''


class Site:
    def __init__(self, manifest: dict):
        self.config = manifest['site']
        self.books = [Book(**book) for book in manifest['books']]
        self.pages: dict[str, Page] = {}
        self.defined: dict[str, set[str]] = defaultdict(set)  # anchors each page has
        self.referenced: dict[str, set[str]] = defaultdict(set)  # anchors something links to
        self.warnings: Counter = Counter()
        self.missing: dict[str, set[str]] = defaultdict(set)
        self._soups: dict[str, BeautifulSoup] = {}

    # ------------------------------------------------------------- planning

    def classify(self, href: str, base: str) -> Ref:
        """Work out what a link in the page at BASE points to."""
        href = (href or '').strip()
        if not href or href.startswith(('javascript:', 'data:')):
            return Ref('none')
        if href.startswith('#'):
            return Ref('fragment', fragment=unquote(href[1:]))
        if href.startswith('//'):
            href = 'https:' + href
        url = urlparse(href)
        if url.scheme in ('mailto', 'tel'):
            return Ref('external', href)
        path = unquote(url.path)
        if url.scheme or url.netloc:
            local = url.netloc.lower() in self.config['legacy_hosts'] and path.startswith('/bjc-r/')
            if not local:
                return Ref('external', href)
        if path.startswith('/bjc-r/'):
            path = path[len('/bjc-r/'):]
        elif path.startswith('/'):
            return Ref('external', self.config['legacy_url'].split('/bjc-r')[0] + href)
        else:
            path = posixpath.join(posixpath.dirname(base), path)
        path = posixpath.normpath(path) if path else ''
        if path in ('.', ''):
            path = 'index.html'
        if path in TOPIC_LAUNCHERS:
            topic = parse_qs(url.query).get('topic', [''])[0]
            return Ref('topic', f'topic/{topic}') if topic else Ref('none')
        return Ref('path', path, unquote(url.fragment), url.query)

    def owner(self, legacy: str) -> Book | None:
        """The book a legacy page belongs to: the most specific root wins."""
        candidates = [book for book in self.books if book.md_path(legacy)]
        return max(candidates, key=lambda book: book.root_length(legacy), default=None)

    def add_page(self, book: Book, key: str, md: str, kind: str, **extra) -> Page:
        page = Page(key=key, book=book, md=md, kind=kind, **extra)
        self.pages[key] = page
        book.pages.append(page)
        return page

    def soup(self, legacy: str) -> BeautifulSoup:
        if legacy not in self._soups:
            self._soups[legacy] = parse_html(read(legacy))
        return self._soups[legacy]

    def fresh_body(self, page: Page):
        """A new parse of the page's content; conversion modifies the tree."""
        if page.kind == 'unit':
            html_text = f'<h2>{page.topic.title}</h2>\n{topic_to_html(page.topic)}'
            return parse_html(html_text).body
        soup = parse_html(read(page.key))
        body = soup.body
        # llab pages put their title in the first <h2>. Pages without one, and
        # index pages whose <h2>s are all sections, are titled by <title>.
        untitled = body.find(['h1', 'h2']) is None or (body.find('h1') is None and len(body.find_all('h2')) >= 4)
        if untitled and soup.title and soup.title.string:
            heading = soup.new_tag('h1')
            heading.string = soup.title.string.strip()
            body.insert(0, heading)
        return body

    def plan(self) -> None:
        for book in self.books:
            self.plan_book(book)
        self.add_linked_pages()
        for book in self.books:
            collisions = find_collisions([page.md for page in book.pages])
            for slug, paths in collisions.items():
                raise SystemExit(f'{book.id}: these pages would share the URL "{slug}": {paths}')

    def plan_book(self, book: Book) -> None:
        self.add_page(book, book.source, 'index.md', 'course')
        body = self.soup(book.source).body
        for link in body.find_all('a', href=True):
            if link.find_parent(class_=list(DEV_DIRECTIVES)):
                continue  # links in notes to other authors are not part of the course
            ref = self.classify(link['href'], book.source)
            if ref.kind == 'topic':
                self.plan_unit(book, ref.value)
            elif ref.kind == 'path' and ref.value not in self.pages and exists(ref.value) \
                    and ref.value.endswith('.html') and self.owner(ref.value) is book:
                page = self.add_page(book, ref.value, book.md_path(ref.value), 'page')
                book.toc.append({'file': page.md})

    def plan_unit(self, book: Book, topic_path: str) -> None:
        if topic_path in self.pages or not exists(topic_path):
            return
        topic = parse_topic(topic_path, read(topic_path))
        sections = []
        for section in topic.sections:
            own = []
            for item in section.items:
                ref = self.classify(item.url, topic_path) if item.url else Ref('none')
                if ref.kind == 'path' and ref.value.endswith('.html') and exists(ref.value) \
                        and self.owner(ref.value) is book and ref.value not in own:
                    own.append(ref.value)
            sections.append((section, own))
        folders = [posixpath.dirname(book.md_path(path)) for _, own in sections for path in own]
        folder = posixpath.commonpath(folders) if folders and all(folders) else ''
        index = f'{folder}/index.md' if folder else ''
        taken = {page.md for page in book.pages}
        if not index or index in taken:
            index = re.sub(r'(\.es)?\.topic$', '.md', posixpath.basename(topic_path))
        self.add_page(book, topic_path, index, 'unit', topic=topic)
        entry = {'file': index, 'children': []}
        for section, own in sections:
            children = []
            for path in own:
                if path in self.pages:
                    continue  # a page listed twice goes in the table of contents once
                page = self.add_page(book, path, book.md_path(path), 'page')
                children.append({'file': page.md})
            if not children:
                continue
            title = plain(section.title)
            if title:
                entry['children'].append({'title': title, 'children': children})
            else:
                entry['children'] += children
        if not entry['children']:
            del entry['children']
        book.toc.append(entry)

    def add_linked_pages(self) -> None:
        """Convert pages that are linked to but listed in no topic file."""
        queue = list(self.pages.values())
        while queue:
            page = queue.pop(0)
            body = self.fresh_body(page)
            for link in body.find_all('a', href=True):
                if link.find_parent(class_=list(DEV_DIRECTIVES)):
                    continue
                ref = self.classify(link['href'], page.key)
                if ref.kind != 'path' or ref.value in self.pages or not ref.value.endswith('.html'):
                    continue
                owner = self.owner(ref.value)
                if owner is None or not exists(ref.value):
                    continue
                queue.append(self.add_page(owner, ref.value, owner.md_path(ref.value), 'page', hidden=True))

    # ------------------------------------------------------------ conversion

    def convert_page(self, page: Page, final: bool) -> tuple[str, str]:
        ctx = Context(self, page, final)
        return HtmlToMyst(ctx).convert(self.fresh_body(page))

    def run(self, only: list[str] | None, out_dir: Path) -> None:
        self.plan()
        for page in self.pages.values():  # first pass: learn which anchors exist and which are used
            self.convert_page(page, final=False)
        self.warnings.clear()
        self.missing.clear()
        for book in self.books:
            if only and book.id not in only:
                continue
            self.write_book(book, out_dir / book.id)
        if not only:
            shared = out_dir / '_shared'
            shared.mkdir(parents=True, exist_ok=True)
            site_settings = {key: self.config[key] for key in ('courses_url', 'legacy_url')}
            (shared / 'site.json').write_text(json.dumps(site_settings, indent=2) + '\n')
            urls = {page.key: f'{page.book.id}/{page.slug}'.rstrip('/') + ('/' if not page.slug else '')
                    for page in self.pages.values()}
            (out_dir / 'legacy-urls.json').write_text(json.dumps(dict(sorted(urls.items())), indent=1) + '\n')

    def write_book(self, book: Book, book_dir: Path) -> None:
        book_dir.mkdir(parents=True, exist_ok=True)
        for old in book_dir.rglob('*.md'):
            if '_build' not in old.parts:
                old.unlink()
        for page in book.pages:
            page.title, markdown = self.convert_page(page, final=True)
            target = book_dir / page.md
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(markdown, encoding='utf-8')
        for folder in sorted(book_dir.rglob('*'), reverse=True):
            if folder.is_dir() and '_build' not in folder.parts and not any(folder.iterdir()):
                folder.rmdir()
        (book_dir / 'myst.yml').write_text(self.myst_config(book), encoding='utf-8')
        print(f'{book.id}: {len(book.pages)} pages '
              f'({sum(page.hidden for page in book.pages)} outside the table of contents)')

    def header_menus(self, book: Book) -> list[dict]:
        """The menus in the header. The left-hand navigation shows one unit at
        a time (see bjc.css), so the header is how readers change unit."""
        units_label, more_label = NAV_LABELS[book.language]
        by_md = {page.md: page for page in book.pages}
        units, others = [], []
        for entry in book.toc:
            page = by_md[entry['file']]
            (units if page.kind == 'unit' else others).append({'title': page.title, 'url': f'/{page.slug}'})
        menus = [{'title': units_label, 'children': units}] if units else []
        return menus + ([{'title': more_label, 'children': others}] if others else [])

    def myst_config(self, book: Book) -> str:
        shared = '../_shared'
        hidden = [{'file': page.md, 'hidden': True} for page in sorted(book.pages, key=lambda p: p.md) if page.hidden]
        config = {
            'version': 1,
            'project': {
                'title': book.title,
                'short_title': book.short_title,
                'description': book.description,
                'license': 'CC-BY-NC-SA-4.0',
                'github': self.config['github'],
                'plugins': [f'{shared}/bjc.es.mjs' if book.language == 'es' else f'{shared}/bjc.mjs'],
                'error_rules': [
                    # The same anchor name (vocab-1, exam-1...) is used on many pages.
                    # Links always name the page as well, so they are not ambiguous.
                    {'rule': 'identifier-is-unique', 'severity': 'ignore'},
                    # Animated GIFs and very large images are served as they are.
                    {'rule': 'image-format-optimizes', 'severity': 'ignore'},
                ],
                'toc': [{'file': 'index.md'}] + book.toc + hidden,
            },
            'site': {
                'template': 'book-theme',
                'title': book.short_title,
                'nav': self.header_menus(book),
                'parts': {'footer': f'{shared}/footer.md'},
                'options': {
                    'logo': f'{shared}/bjc-logo.png',
                    'logo_text': book.short_title,
                    'favicon': f'{shared}/favicon.ico',
                    'style': f'{shared}/bjc.css',
                    # Page URLs follow the folder structure: /unit/lab/page
                    'folders': True,
                    # Links to the other BJC books open in the same tab.
                    'internal_domains': urlparse(self.config['courses_url']).netloc,
                },
            },
        }
        header = (
            f'# Jupyter Book 2 configuration for the "{book.id}" book.\n'
            f'# Generated by utilities/jupyterbook/convert.py from {book.source} and the\n'
            '# .topic files it links to. See books/README.md.\n'
        )
        return header + yaml.safe_dump(config, sort_keys=False, allow_unicode=True, width=100)


class Context(PageContext):
    """Answers html2myst's questions for one page of one book."""

    def __init__(self, site: Site, page: Page, final: bool):
        self.site = site
        self.page = page
        self.final = final
        self.lang = page.book.language
        self.folder = posixpath.join(BOOKS_DIR, page.book.id, posixpath.dirname(page.md))

    def warn(self, message: str) -> None:
        self.site.warnings[message] += 1

    def anchor(self, name: str) -> str | None:
        name = name.strip()
        if not name:
            return None
        self.site.defined[self.page.key].add(name)
        return anchor_label(name) if self.final and name in self.site.referenced[self.page.key] else None

    def relative(self, repo_path: str) -> str:
        return posixpath.relpath(repo_path, self.folder)

    def legacy_url(self, ref: Ref) -> str:
        url = f'{self.site.config["legacy_url"]}/{ref.value}'
        if ref.query:
            url += f'?{ref.query}'
        return url + (f'#{ref.fragment}' if ref.fragment else '')

    def page_link(self, target: Page, fragment: str) -> str | None:
        suffix = ''
        if fragment:
            self.site.referenced[target.key].add(fragment)
            if self.final and fragment in self.site.defined[target.key]:
                suffix = f'#{anchor_label(fragment)}'
        if target.book is self.page.book:
            if target is self.page and not suffix:
                return None  # a link to a place on this page that no longer exists
            return posixpath.relpath(target.md, posixpath.dirname(self.page.md)) + suffix
        return f'course:{target.book.id}/{target.slug}{suffix}'

    def link(self, href: str, classes: list[str]) -> str | None:
        ref = self.site.classify(href, self.page.key)
        if ref.kind == 'none':
            return None
        if ref.kind == 'external':
            return ref.value
        if ref.kind == 'fragment':
            return self.page_link(self.page, ref.fragment)
        if ref.kind == 'topic':
            target = self.site.pages.get(ref.value)
            if target is not None:
                return self.page_link(target, '')
            return f'{self.site.config["legacy_url"]}/topic/topic.html?topic={ref.value[len("topic/"):]}'
        target = self.site.pages.get(ref.value)
        if target is not None:
            return self.page_link(target, ref.fragment)
        if {'run', 'js-run'} & set(classes):
            # "Run in Snap!" links. Snap! options may follow the file name
            # (project.xml&editMode&noRun); the plugin builds the full URL.
            project, _, snap_options = ref.value.partition('&')
            if exists(project):
                return f'snap:{project}' + (f'&{snap_options}' if snap_options else '')
        if exists(ref.value) and not ref.value.endswith('.html'):
            return self.relative(ref.value)
        if not exists(ref.value):
            self.site.missing[ref.value].add(self.page.key)
        return self.legacy_url(ref)

    def asset(self, src: str) -> str | None:
        ref = self.site.classify(src, self.page.key)
        if ref.kind == 'external':
            return ref.value
        if ref.kind != 'path':
            return None
        if not exists(ref.value):
            self.site.missing[ref.value].add(self.page.key)
            return None
        return self.relative(ref.value)

    def include(self, path: str):
        ref = self.site.classify(path, self.page.key)
        candidates = [ref.value, f'teacher/includes/{posixpath.basename(ref.value)}']
        for candidate in candidates:
            if exists(candidate):
                body = parse_html(read(candidate)).body
                body.name = 'div'
                return body
        self.site.missing[ref.value].add(self.page.key)
        return None


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--only', action='append', help='convert just this book (repeatable)')
    parser.add_argument('--out', default=str(REPO / BOOKS_DIR), help='where to write the books')
    args = parser.parse_args()

    manifest = yaml.safe_load((Path(__file__).parent / 'courses.yml').read_text())
    site = Site(manifest)
    site.run(args.only, Path(args.out))

    if site.missing:
        print(f'\n{len(site.missing)} linked files do not exist in the repository '
              '(images were dropped, links point at the legacy site):')
        for path, users in sorted(site.missing.items()):
            print(f'  {path}  <- {sorted(users)[0]}' + (f' (+{len(users) - 1} more)' if len(users) > 1 else ''))
    for message, count in site.warnings.most_common():
        print(f'warning: {message} (x{count})')


if __name__ == '__main__':
    main()
