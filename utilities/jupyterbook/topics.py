"""Read llab ``.topic`` files.

A topic file is the legacy table of contents for one unit: a title, then
``heading:`` lines that start a section (a lab), ``resource:``-style lines that
name a page, and ``raw-html:`` lines that are copied through. This is a port of
``llab.parseTopicFile`` (llab/script/topic.js); utilities/build-tools/topic.rb
is the Ruby port of the same code.
"""

from __future__ import annotations

import html
import re
from dataclasses import dataclass, field

RESOURCE_KEYWORDS = ['quiz', 'assignment', 'resource', 'forum', 'video', 'extresource', 'reading', 'group']
HEADING_KEYWORDS = ['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'heading']
INFO_KEYWORDS = ['big-idea', 'learning-goal']
SPECIAL_KEYWORDS = ['raw-html']
ALL_KEYWORDS = RESOURCE_KEYWORDS + HEADING_KEYWORDS + INFO_KEYWORDS + SPECIAL_KEYWORDS


@dataclass
class Item:
    """One line of a section: a page link, an info line, or raw HTML."""

    kind: str  # a resource keyword, an info keyword, or 'raw-html'
    text: str = ''  # link text (HTML allowed) or the raw HTML
    url: str | None = None
    indent: int = 0


@dataclass
class Section:
    title: str = ''  # HTML allowed
    items: list[Item] = field(default_factory=list)


@dataclass
class Topic:
    path: str
    title: str = ''
    sections: list[Section] = field(default_factory=list)

    def pages(self) -> list[Item]:
        """Every item that links somewhere, in reading order."""
        return [item for section in self.sections for item in section.items if item.url]


def _strip_comments(line: str) -> str:
    # `//` starts a comment only at the start of a line or after whitespace,
    # which leaves the `//` in URLs alone.
    return re.sub(r'(\s|^)//.*', '', line)


def _keyword(line: str, keywords: list[str]) -> str | None:
    for keyword in keywords:
        if re.match(rf'^\s*{re.escape(keyword)}\s*:', line, re.I):
            return keyword
    return None


def _is_keyword_line(line: str) -> bool:
    return _keyword(line, ALL_KEYWORDS) is not None


def _content(line: str) -> tuple[str, str | None]:
    """Split ``keyword: Text [url]`` into its text and URL."""
    rest = line.split(':', 1)[1] if ':' in line else ''
    parts = re.split(r'\[|\]', rest)
    url = parts[1].strip() if len(parts) > 1 else None
    return parts[0].strip(), (url or None)


def _indent_level(line: str, tab_size: int = 4) -> int:
    leading = re.match(r'^(\s*)', line).group(1)
    return leading.count('\t') + leading.count(' ') // tab_size


def parse_topic(path: str, text: str) -> Topic:
    topic = Topic(path=path)
    section: Section | None = None
    lines = text.replace('\r', '').split('\n')
    index = 0
    while index < len(lines):
        raw_line = _strip_comments(lines[index])
        line = raw_line.strip()
        index += 1
        if not line or line.startswith('}'):
            continue
        if re.match(r'^title:', line):
            topic.title = line[6:].strip()
        elif line.startswith('{'):
            section = Section()
            topic.sections.append(section)
        elif section is None:
            continue  # content before the opening brace is not rendered
        elif re.match(r'^raw-html', line):
            pieces = [line.split(':', 1)[1].strip()] if ':' in line else []
            # Raw HTML runs until a blank line, a closing brace or a keyword.
            while index < len(lines):
                following = _strip_comments(lines[index]).strip()
                if not following or following.startswith('}') or _is_keyword_line(following):
                    break
                pieces.append(following)
                index += 1
            section.items.append(Item(kind='raw-html', text='\n'.join(piece for piece in pieces if piece)))
        elif _keyword(line, HEADING_KEYWORDS):
            if section.items or section.title:
                section = Section()
                topic.sections.append(section)
            section.title = _content(line)[0]
        elif _keyword(line, INFO_KEYWORDS):
            section.items.append(Item(kind=_keyword(line, INFO_KEYWORDS), text=_content(line)[0],
                                      indent=_indent_level(raw_line)))
        else:
            kind = _keyword(line, RESOURCE_KEYWORDS) or 'text'
            text_part, url = _content(line) if ':' in line else (line, None)
            section.items.append(Item(kind=kind, text=text_part, url=url, indent=_indent_level(raw_line)))
    return topic


def topic_to_html(topic: Topic) -> str:
    """Render a topic the way llab would, as HTML the page converter can read.

    Sections become ``<h3>`` headings; runs of page links become lists, and
    raw HTML is spliced in between. Building one HTML string per topic lets a
    ``raw-html:`` line open a tag that a later line closes, which topic files
    rely on.
    """
    out: list[str] = []
    for section in topic.sections:
        if section.title:
            out.append(f'<h3>{section.title}</h3>')
        open_list = open_item = False

        def close(list_too: bool):
            nonlocal open_list, open_item
            if open_item:
                out.append('</li>')
                open_item = False
            if list_too and open_list:
                out.append('</ul>')
                open_list = False

        for item in section.items:
            is_link = item.kind in RESOURCE_KEYWORDS or item.kind == 'text'
            if item.kind == 'raw-html':
                # A list right after a page link is a note about that page
                # ("2-4 days"), so it goes inside the link's list item.
                if open_item and item.text.lstrip().lower().startswith(('<ul', '<ol')):
                    out.append(item.text)
                else:
                    close(list_too=True)
                    out.append(item.text)
            elif item.kind in INFO_KEYWORDS:
                close(list_too=True)
                label = 'Big Idea' if item.kind == 'big-idea' else 'Learning Goal'
                out.append(f'<p><strong>{label}:</strong> {item.text}</p>')
            elif is_link and (item.url or item.text):
                close(list_too=False)
                if not open_list:
                    out.append('<ul class="topic-pages">')
                    open_list = True
                link = f'<a href="{html.escape(item.url, quote=True)}">{item.text}</a>' if item.url else item.text
                out.append(f'<li>{link}')
                open_item = True
        close(list_too=True)
    return '\n'.join(out)
