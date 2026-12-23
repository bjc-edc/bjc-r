"""Turn a legacy llab HTML page into MyST Markdown.

The legacy pages are hand-written HTML that leans on a small vocabulary of
CSS classes (``forYouToDo``, ``vocabFullWidth``, ``assessment-data`` ...).
This module walks a parsed page and writes the same content as MyST: plain
Markdown where Markdown can say it, the BJC directives and roles defined in
``books/_shared/bjc-core.mjs`` for the classed boxes and quizzes, and raw
HTML only for tables that Markdown cannot express.

``HtmlToMyst`` knows nothing about books or file layout. Everything that
depends on where a page lives (what a link points at, where an image is) is
answered by the ``PageContext`` it is given.
"""

from __future__ import annotations

import html
import json
import re
import unicodedata
from dataclasses import dataclass, field

from bs4 import Comment, NavigableString, Tag

BR = '\x00BR\x00'  # placeholder for <br> while a run of inline content is assembled
ROLE = '\x01'  # placeholder for the `{` that opens a role this module wrote itself

INLINE_TAGS = {
    'a', 'abbr', 'b', 'big', 'br', 'cite', 'code', 'del', 'em', 'font', 'i', 'img', 'ins', 'kbd', 'label',
    'mark', 'nobr', 'q', 's', 'samp', 'small', 'span', 'strike', 'strong', 'sub', 'sup', 'tt', 'u', 'var', 'wbr',
}
SKIPPED_TAGS = {'script', 'style', 'link', 'meta', 'noscript', 'head', 'title', 'area', 'template'}
# Containers with no meaning of their own: convert what is inside them.
# (<map>: llab showed the descriptions inside an image map on hover; here
# they are listed under the image.)
TRANSPARENT_TAGS = {'section', 'main', 'article', 'header', 'footer', 'figure', 'form', 'body', 'html', 'center',
                    'tbody', 'thead', 'font', 'nav', 'figcaption', 'map'}

# class on a <div> -> (directive, value of its `:size:` option)
BOX_DIRECTIVES = {
    'forYouToDo': ('for-you-to-do', None),
    'ifTime': ('if-time', None),
    'takeItFurther': ('take-it-further', None),
    'takeItTeased': ('take-it-further', None),
    'takeNote': ('take-note', None),
    'learn': ('learn', None),
    'vocab': ('vocab', None),
    'vocabBig': ('vocab', 'big'),
    'vocabFullWidth': ('vocab', 'full'),
    'vocabSummary': ('vocab', 'full'),
    'exam': ('ap-exam', None),
    'examBig': ('ap-exam', 'big'),
    'examFullWidth': ('ap-exam', 'full'),
    'examSummary': ('ap-exam', 'full'),
    'atwork': ('at-work', None),
    'atworkFullWidth': ('at-work', 'full'),
    'dialogue': ('dialogue', None),
    'sidenote': ('sidenote', None),
    'sidenoteBig': ('sidenote', 'big'),
    'endnote': ('endnote', None),
}
# Notes to other authors. The plugin renders these only when BJC_DEV_NOTES=1.
DEV_DIRECTIVES = {'todo': 'todo', 'comment': 'comment', 'commentBig': 'comment', 'python': 'python-preview'}
DEV_ROLES = {'ap-standard': 'ap-standard', 'csta-standard': 'csta-standard'}
# Classes that only made sense to llab's CSS or JavaScript.
DROPPED_CLASSES = {'topic_link', 'topic_container', 'anchor-target', 'collapse', 'collapsed', 'show', 'full',
                   'summaryBox', 'inline', 'js-run', 'run', 'snap-project'}
# <img> classes that are worth keeping; anything else is layout llab applied by default.
IMAGE_CLASSES = {'noshadow', 'imageRight', 'imageLeft', 'indent', 'smallindent', 'nopadtb', 'nopad', 'center',
                 'imageCenter', 'inline-block', 'button', 'hatblock'}
BLOCK_IMAGE_CLASSES = {'indent', 'smallindent', 'center', 'imageCenter'}
LIST_TYPES = {'A': 'upper-alpha', 'a': 'lower-alpha', 'I': 'upper-roman', 'i': 'lower-roman'}

# Markdown percent-encodes anything else in an image path, and MyST then fails
# to find the file. Such images are written as <img> or {image} instead.
MARKDOWN_SAFE_PATH = re.compile(r'[A-Za-z0-9_./+(),@=~:-]+')
BLOCK_START = re.compile(r'^(#{1,6}(\s|$)|>|[-+*](\s|$)|\d+[.)](\s|$)|:(\s|:)|={3,}\s*$|-{3,}\s*$|\+{3,}|%|\|)')


class PageContext:
    """What the converter must ask about the page's surroundings."""

    lang = 'en'

    def link(self, href: str, classes: list[str]) -> str | None:
        """The Markdown link target for a legacy ``href``, or None to drop the link."""
        raise NotImplementedError

    def asset(self, src: str) -> str | None:
        """The path (relative to the new page) or URL of an image or media file."""
        raise NotImplementedError

    def include(self, path: str) -> str | None:
        """The HTML behind a ``w3-include-html`` attribute."""
        raise NotImplementedError

    def anchor(self, name: str) -> str | None:
        """The label to give an anchor, or None when nothing links to it."""
        raise NotImplementedError

    def warn(self, message: str) -> None:
        pass


def classes_of(el: Tag) -> list[str]:
    value = el.get('class') or []
    names = value.split() if isinstance(value, str) else list(value)
    # Typos such as class="indent"" would otherwise end up in the output.
    return [name for name in names if re.fullmatch(r'[A-Za-z_][\w-]*', name)]


def is_punctuation(char: str) -> bool:
    return unicodedata.category(char)[0] in ('P', 'S')


def collapse_ws(text: str) -> str:
    return re.sub(r'[ \t\r\n\f]+', ' ', text)


def escape_text(text: str) -> str:
    """Escape the characters Markdown or MyST would read as markup."""
    text = text.replace('\\', '\\\\')
    text = re.sub(r'([`*_\[\]<$~])', r'\\\1', text)
    text = re.sub(r'&(?=#?\w+;)', r'\\&', text)
    return text.replace('\u00a0', '&nbsp;')


def escape_attr(text: str) -> str:
    return html.escape(collapse_ws(text).strip(), quote=True)


def code_span(text: str) -> str:
    text = collapse_ws(text).strip()
    if not text:
        return ''
    longest = max((len(run) for run in re.findall(r'`+', text)), default=0)
    fence = '`' * (longest + 1)
    pad = ' ' if text.startswith('`') or text.endswith('`') else ''
    return f'{fence}{pad}{text}{pad}{fence}'


def role(name: str, text: str) -> str:
    text = collapse_ws(text).strip()
    if not text:
        return ''
    longest = max((len(run) for run in re.findall(r'`+', text)), default=0)
    fence = '`' * (longest + 1)
    pad = ' ' if text.startswith('`') or text.endswith('`') else ''
    return f'{ROLE}{name}}}{fence}{pad}{text}{pad}{fence}'


def link_destination(target: str) -> str:
    if re.search(r'[\s()<>]', target):
        return '<' + target.replace('<', '%3C').replace('>', '%3E') + '>'
    return target


def indent(text: str, prefix: str) -> str:
    return '\n'.join((prefix + line) if line.strip() else '' for line in text.split('\n'))


def escape_block_start(line: str) -> str:
    """Stop a line of prose from being read as a heading, list, quote..."""
    return '\\' + line if BLOCK_START.match(line) else line


def directive(name: str, arg: str = '', options: dict | None = None, body: list[str] | str = '') -> str:
    """A colon-fenced directive whose fence is longer than any fence inside it."""
    body_text = body if isinstance(body, str) else '\n\n'.join(body)
    deepest = max((len(match) for match in re.findall(r'^\s*(:{3,})', body_text, re.M)), default=2)
    fence = ':' * (deepest + 1)
    lines = [f'{fence}{{{name}}}' + (f' {arg}' if arg else '')]
    for key, value in (options or {}).items():
        if value is None or value is False:
            continue
        lines.append(f':{key}:' if value is True else f':{key}: {value}')
    if body_text.strip():
        # A blank line ends the options; without it a body that starts with
        # `:word:` or `---` would itself be read as options.
        if len(lines) > 1 or re.match(r'\s*(:[^:\s][^:\n]*:(\s|$)|---)', body_text):
            lines.append('')
        lines.append(body_text)
    lines.append(fence)
    return '\n'.join(lines)


@dataclass
class PageCounters:
    vocab: int = 0
    exam: int = 0
    self_check: int = 0
    stats: dict = field(default_factory=dict)


class HtmlToMyst:
    def __init__(self, ctx: PageContext):
        self.ctx = ctx
        self.counters = PageCounters()

    # ------------------------------------------------------------------ entry

    def convert(self, root: Tag) -> tuple[str, str]:
        """Convert a page body. Returns ``(title, markdown)``.

        The page's first ``<h2>`` is its title in llab; it becomes the
        Markdown ``#`` heading, which is also the page title in MyST.
        """
        self.prepare(root)
        heading = root.find(['h1', 'h2'])
        title_md = title_text = ''
        title_anchors: list[str] = []
        if heading is not None:
            title_anchors = self.pull_anchors(heading)
            title_md = self.inline_text(heading.contents)
            title_text = self.plain_text(heading)
            heading.extract()
        blocks = title_anchors + self.blocks(root)
        body = '\n\n'.join(blocks)
        if title_md:
            body = f'# {title_md}\n\n{body}'
        body = re.sub(r'\n{3,}', '\n\n', body).strip() + '\n'
        return title_text, body.replace(ROLE, '{')

    def prepare(self, root: Tag) -> None:
        """Rewrite llab idioms that span more than one element."""
        # <div w3-include-html="..."> is filled in by JavaScript at page load.
        for holder in root.find_all(attrs={'w3-include-html': True}):
            included = self.ctx.include(holder['w3-include-html'])
            del holder['w3-include-html']
            if included is not None:
                holder.clear()
                holder.append(included)
        # Bootstrap "collapse": a link toggles a hidden <div> somewhere else.
        # MyST has dropdowns instead, so the link's text becomes the title of
        # a dropdown that replaces the <div>.
        for toggle in root.find_all('a', attrs={'data-bs-toggle': 'collapse'}):
            target_id = (toggle.get('href') or toggle.get('data-bs-target') or '').lstrip('#')
            target = root.find(id=target_id) if target_id else None
            if target is None:
                toggle['data-bjc-toggle'] = 'text'
                continue
            if not target.get('data-bjc-title'):
                target['data-bjc-title'] = self.inline_text(toggle.contents) or 'Details'
                target['data-bjc-collapse'] = '1'
            toggle['data-bjc-toggle'] = 'solo' if self.is_alone(toggle) else 'text'

    def is_alone(self, el: Tag) -> bool:
        """True if nothing but EL (and whitespace or <br>) is in its line."""
        for direction in ('previous_siblings', 'next_siblings'):
            for sibling in getattr(el, direction):
                if isinstance(sibling, Comment):
                    continue
                if isinstance(sibling, NavigableString):
                    if sibling.strip(' \t\r\n\u00a0:'):
                        return False
                    continue
                if sibling.name == 'br' or self.is_block(sibling):
                    break
                return False
        return True

    # ------------------------------------------------------------ predicates

    def is_block(self, el: Tag) -> bool:
        name = el.name
        if name in SKIPPED_TAGS:
            return False
        if name == 'pre':
            return 'inline' not in classes_of(el)
        if name == 'img':
            return bool(BLOCK_IMAGE_CLASSES & set(classes_of(el)))
        if name == 'span' and 'katex-block' in classes_of(el):
            return True
        return name not in INLINE_TAGS

    def has_block_descendant(self, el: Tag) -> bool:
        return any(self.is_block(child) for child in el.find_all(True))

    # ---------------------------------------------------------------- blocks

    def blocks(self, el: Tag) -> list[str]:
        """Convert the children of EL to a list of Markdown blocks."""
        out: list[str] = []
        run: list = []
        for child in list(el.children):
            if isinstance(child, Comment):
                continue
            if isinstance(child, NavigableString):
                run.append(child)
                continue
            if child.name in SKIPPED_TAGS:
                continue
            if self.is_block(child):
                out += self.flush(run)
                run = []
                out += self.block(child)
            elif child.name != 'a' and self.has_block_descendant(child):
                # Inline markup wrapped around blocks, e.g. <strong><ul>...
                out += self.flush(run)
                run = []
                out += self.blocks(child)
            else:
                run.append(child)
        out += self.flush(run)
        return [block for block in out if block.strip()]

    def flush(self, run: list) -> list[str]:
        """Turn a run of inline nodes into paragraphs and standalone images."""
        if not any(isinstance(node, Tag) or node.strip() for node in run):
            return []
        # Split the run at <br>s. One <br> is a line break inside a paragraph;
        # two or more in a row separate paragraphs.
        segments: list[tuple[int, list]] = []  # (number of <br>s before it, nodes)
        current: list = []
        breaks = 0
        for node in run:
            if isinstance(node, Tag) and node.name == 'br':
                if current:
                    segments.append((breaks, current))
                    current = []
                    breaks = 0
                breaks += 1
            else:
                if isinstance(node, NavigableString) and not node.strip() and not current:
                    continue
                current.append(node)
        if current:
            segments.append((breaks, current))

        out: list[str] = []
        paragraph: list[str] = []

        def end_paragraph():
            if paragraph:
                out.append('\\\n'.join(escape_block_start(line) for line in paragraph))
                paragraph.clear()

        for breaks_before, nodes in segments:
            image = self.lone_image(nodes)
            if image is not None:
                end_paragraph()
                out.append(self.block_image(image))
                continue
            # A floated image at the start of a line floats beside what follows.
            while nodes and isinstance(nodes[0], Tag) and nodes[0].name == 'img' and \
                    {'imageRight', 'imageLeft'} & set(classes_of(nodes[0])):
                end_paragraph()
                out.append(self.block_image(nodes[0]))
                nodes = nodes[1:]
            text = self.inline_text(nodes)
            if not text.replace('&nbsp;', '').strip():
                continue  # spacing made of non-breaking spaces
            if breaks_before >= 2:
                end_paragraph()
            paragraph.append(text)
        end_paragraph()
        return out

    def lone_image(self, nodes: list) -> Tag | None:
        found = None
        for node in nodes:
            if isinstance(node, NavigableString):
                if node.strip():
                    return None
            elif node.name == 'img' and found is None:
                found = node
            else:
                return None
        return found

    def block(self, el: Tag) -> list[str]:
        name = el.name
        if name == 'div':
            return self.div(el)
        if name == 'p':
            return self.paragraph(el)
        if name in ('ul', 'ol'):
            return self.list(el)
        if name == 'table':
            return self.table(el)
        if name == 'pre':
            return self.code_block(el)
        if re.fullmatch(r'h[1-6]', name):
            return self.heading(el)
        if name == 'blockquote':
            inner = '\n\n'.join(self.blocks(el))
            return [indent(inner, '> ').replace('\n\n', '\n>\n')] if inner else []
        if name == 'hr':
            return ['---']
        if name == 'img':
            return [self.block_image(el)]
        if name == 'span':  # katex-block
            return [f'$$\n{el.get_text().strip()}\n$$']
        if name == 'iframe':
            return self.iframe(el)
        if name == 'details':
            return self.details(el)
        if name == 'li':  # a stray <li> outside a list
            return self.blocks(el)
        if name in ('video', 'audio', 'embed', 'object'):
            return [self.html(el)]
        if name == 'dl':
            return self.definition_list(el)
        if name in TRANSPARENT_TAGS or name in ('td', 'th', 'tr', 'dd', 'dt', 'caption', 'summary'):
            return self.blocks(el)
        self.ctx.warn(f'unhandled <{name}>, kept its contents')
        return self.blocks(el)

    def anchor_before(self, el: Tag) -> list[str]:
        label = self.ctx.anchor(el.get('id') or '') if el.get('id') else None
        return [role('anchor', label)] if label else []

    def paragraph(self, el: Tag) -> list[str]:
        out = self.anchor_before(el) + self.blocks(el)
        kept = [c for c in classes_of(el) if c in ('indent', 'center', 'blockquote', 'small', 'smallindent')]
        if 'center' in (el.get('align') or '') or 'text-align:center' in (el.get('style') or '').replace(' ', ''):
            kept.append('center')
        if kept and out:
            return [directive('div', options={'class': ' '.join(dict.fromkeys(kept))}, body=out)]
        return out

    def pull_anchors(self, el: Tag) -> list[str]:
        """Take the <a name> anchors out of a heading; they go in front of it."""
        out = []
        for marker in el.find_all('a', href=False):
            name = marker.get('name') or marker.get('id')
            label = self.ctx.anchor(name) if name else None
            if label:
                out.append(role('anchor', label))
            if not marker.get_text().strip(' \u00a0'):
                marker.extract()
            else:
                marker.unwrap()
        return out

    def heading(self, el: Tag) -> list[str]:
        anchors = self.anchor_before(el) + self.pull_anchors(el)
        text = self.inline_text(el.contents).replace('\\\n', ' ').replace('\n', ' ')
        text = re.sub(r'(&nbsp;|\s)+$', '', text)
        if not text:
            return anchors
        if 'box-head' in classes_of(el):
            return anchors + [self.strong(text)]
        # llab pages use <h2> for the page title, so sections start at <h3>.
        level = {'h1': 1, 'h2': 2, 'h3': 2, 'h4': 3, 'h5': 4, 'h6': 5}[el.name]
        return anchors + ['#' * level + ' ' + text]

    def strong(self, text: str) -> str:
        return f'**{text}**' if not is_punctuation(text[0]) and not is_punctuation(text[-1]) \
            else f'<strong>{text}</strong>'

    # ------------------------------------------------------------------ divs

    def div(self, el: Tag) -> list[str]:
        classes = classes_of(el)
        anchor = self.anchor_before(el) if not el.get('data-bjc-collapse') else []

        if 'assessment-data' in classes:
            return anchor + self.quiz(el)
        if el.get('data-bjc-collapse'):
            body = self.blocks(el)
            return [directive('dropdown', el['data-bjc-title'], body=body)] if body else []
        for cls, name in DEV_ROLES.items():
            if cls in classes:
                return [role(name, el.get_text())]
        for cls, name in DEV_DIRECTIVES.items():
            if cls in classes:
                body = self.blocks(el)
                return [directive(name, body=body)] if body else []
        if 'katex-block' in classes or 'katex' in classes:
            return [f'$$\n{el.get_text().strip()}\n$$']
        if 'box-head' in classes or 'header' in classes and 'bordered-table' in classes_of(el.parent or el):
            text = self.inline_text(el.contents)
            return anchor + ([self.strong(text)] if text else [])

        for cls in classes:
            if cls in BOX_DIRECTIVES:
                name, size = BOX_DIRECTIVES[cls]
                if name in ('vocab', 'ap-exam'):
                    anchor = self.numbered_anchor(el, name)
                extra = [c for c in classes if c not in BOX_DIRECTIVES and c not in DROPPED_CLASSES]
                options = {'size': size, 'open': 'show' in classes and name in ('if-time', 'take-it-further'),
                           'class': ' '.join(extra) or None}
                body = self.blocks(el)
                return anchor + ([directive(name, options=options, body=body)] if body else [])

        body = self.blocks(el)
        if 'topic_link' in classes and len(body) == 1:
            # A course page lists its units as a column of links; an indented
            # list under one of them is a sub-item of the unit above it.
            return anchor + [indent(body[0], '  ') if body[0].startswith('- ') else '- ' + indent(body[0], '  ').lstrip()]
        kept = [c for c in classes if c not in DROPPED_CLASSES]
        style = (el.get('style') or '').replace(' ', '').lower()
        if 'float:right' in style:
            kept.append('imageRight')
        if 'text-align:center' in style:
            kept.append('center')
        if not body:
            return anchor
        if kept:
            return anchor + [directive('div', options={'class': ' '.join(dict.fromkeys(kept))}, body=body)]
        return anchor + body

    def numbered_anchor(self, el: Tag, name: str) -> list[str]:
        """llab numbers every vocab and exam box on a page (#vocab-1, #exam-2)
        so the generated summary pages can link straight to them."""
        out = []
        classes = ' '.join(classes_of(el))
        if 'vocab' in classes:
            self.counters.vocab += 1
            out.append(f'vocab-{self.counters.vocab}')
        if 'examFullWidth' in classes:
            self.counters.exam += 1
            out.append(f'exam-{self.counters.exam}')
        if el.get('id'):
            out.append(el['id'])
        labels = [self.ctx.anchor(candidate) for candidate in out]
        return [role('anchor', label) for label in dict.fromkeys(labels) if label]

    def quiz(self, el: Tag) -> list[str]:
        """A llab multiple-choice question becomes a ``self-check`` directive."""
        self.counters.self_check += 1
        anchor = self.ctx.anchor(f'self-check-{self.counters.self_check}')
        correct = set()
        for declaration in el.find_all(class_='correctResponse'):
            correct |= {part.strip() for part in (declaration.get('identifier') or '').split(',') if part.strip()}
        prompt = el.find(class_='prompt')
        standards = []
        if prompt is not None:
            for tag in prompt.find_all(class_=['ap-standard', 'csta-standard']):
                standards.append(collapse_ws(tag.get_text()).strip())
                tag.extract()
        # Anything else in the question, such as the "from Lab 1, Page 3" link
        # on the unit summary pages, goes above the prompt.
        parts = {'prompt', 'choice', 'responseDeclaration'}
        body = []
        for child in el.find_all(True, recursive=False):
            if not parts & set(classes_of(child)):
                body += self.block(child) if self.is_block(child) else self.flush([child])
        body += self.blocks(prompt) if prompt is not None else []
        for choice in el.find_all(class_='choice'):
            text_el = choice.find(class_='text')
            feedback_el = choice.find(class_='feedback')
            text = self.blocks(text_el) if text_el is not None else []
            feedback = self.blocks(feedback_el) if feedback_el is not None else []
            options = {'correct': (choice.get('identifier') or '') in correct}
            simple = len(text) == 1 and '\n' not in text[0] and not text[0].startswith((':::', '```', '$$', '|'))
            if simple:
                body.append(directive('choice', text[0], options, feedback))
            else:
                inner = text + ([directive('feedback', body=feedback)] if feedback else [])
                body.append(directive('choice', '', options, inner))
        options = {'standard': json.dumps(', '.join(standards)) if standards else None}
        return ([role('anchor', anchor)] if anchor else []) + [directive('self-check', '', options, body)]

    def details(self, el: Tag) -> list[str]:
        summary = el.find('summary')
        title = self.inline_text(summary.contents) if summary is not None else 'Details'
        if summary is not None:
            summary.extract()
        body = self.blocks(el)
        return [directive('dropdown', title, {'open': el.has_attr('open')}, body)] if body else []

    def iframe(self, el: Tag) -> list[str]:
        src = el.get('src')
        if not src:
            return []
        if src.startswith('//'):
            src = 'https:' + src
        title = collapse_ws(el.get('title') or '').strip()
        options = {'width': '100%', 'title': json.dumps(title, ensure_ascii=False) if title else None}
        return [directive('iframe', src, options)]

    def definition_list(self, el: Tag) -> list[str]:
        out = []
        for child in el.find_all(['dt', 'dd'], recursive=False):
            text = '\n\n'.join(self.blocks(child))
            if not text:
                continue
            out.append(text if child.name == 'dt' else ': ' + indent(text, '  ').lstrip())
        return ['\n'.join(out)] if out else []

    # ----------------------------------------------------------------- lists

    def list(self, el: Tag) -> list[str]:
        items_with_headings = [li for li in el.find_all('li', recursive=False)
                               if li.find(re.compile(r'^h[1-4]$'), recursive=False)]
        if items_with_headings:
            # A list used only to lay out sections (the vocabulary index):
            # the sections are what matter.
            return [block for li in el.find_all('li', recursive=False) for block in self.blocks(li)]
        style = self.list_style(el)
        # <ol style="list-style-type: square"> looks like, and is, a bulleted list.
        bulleted = style and re.search(r'list-(square|disc|circle|none)', style)
        ordered = el.name == 'ol' and not bulleted
        try:
            number = int(el.get('start', 1))
        except ValueError:
            number = 1
        items: list[str] = []
        single_line = True
        for child in list(el.children):
            if isinstance(child, Comment) or (isinstance(child, NavigableString) and not child.strip()):
                continue
            if isinstance(child, Tag) and child.name == 'li':
                blocks = self.blocks(child)
            elif isinstance(child, Tag) and child.name in ('ul', 'ol') and items:
                # A list nested directly in a list (invalid, but browsers
                # indent it under the previous item).
                nested = '\n\n'.join(self.list(child))
                items[-1] += '\n\n' + indent(nested, '   ' if ordered else '  ')
                single_line = False
                continue
            elif isinstance(child, Tag):
                blocks = self.block(child) if self.is_block(child) else self.flush([child])
            else:
                blocks = self.flush([child])
            marker = f'{number}. ' if ordered else '- '
            if isinstance(child, Tag) and child.name == 'li' and ordered and child.get('value', '').isdigit():
                number = int(child['value'])
                marker = f'{number}. '
            number += 1
            text = '\n\n'.join(blocks) if blocks else '&nbsp;'
            if len(blocks) > 1 or '\n' in text:
                single_line = False
            items.append(marker + indent(text, ' ' * len(marker)).lstrip())
        if not items:
            return []
        out = ('\n' if single_line else '\n\n').join(items)
        if style in ('list-square', 'list-disc') and el.name == 'ol':
            style = None  # plain bullets need no wrapper
        if style:
            return [directive('div', options={'class': style}, body=out)]
        return [out]

    def list_style(self, el: Tag) -> str | None:
        classes = [c for c in classes_of(el) if c in ('horizontal', 'tight')]
        style = (el.get('style') or '').replace(' ', '').lower()
        match = re.search(r'list-style(?:-type)?:([a-z-]+)', style)
        kind = LIST_TYPES.get(el.get('type') or '') or (match.group(1) if match else None)
        if kind and kind not in ('decimal', 'disc'):
            classes.append(f'list-{kind}')
        return ' '.join(classes) or None

    # ---------------------------------------------------------------- tables

    def table(self, el: Tag) -> list[str]:
        classes = [c for c in classes_of(el) if c not in ('table',)]
        rows = el.find_all('tr')
        # Nested tables and their rows belong to the inner table.
        rows = [row for row in rows if row.find_parent('table') is el]
        if not rows:
            return []
        caption = el.find('caption')
        simple = self.simple_table(rows) if caption is None else None
        text = simple if simple is not None else self.html_table(el, rows, caption)
        wrapper = ' '.join(['bjc-table'] + classes)
        return [directive('div', options={'class': wrapper}, body=text)]

    def simple_table(self, rows: list[Tag]) -> str | None:
        """A pipe table, if the table is a plain grid with one header row."""
        grid = []
        for index, row in enumerate(rows):
            cells = row.find_all(['td', 'th'], recursive=False)
            if not cells:
                return None
            for cell in cells:
                if cell.get('colspan') or cell.get('rowspan'):
                    return None
                if (cell.name == 'th') != (index == 0):
                    return None
                if any(self.is_block(child) for child in cell.find_all(True)) or cell.find('br'):
                    return None
            grid.append([self.inline_text(cell.contents).replace('|', '\\|') or ' ' for cell in cells])
        if len(grid) < 2 or len({len(row) for row in grid}) != 1:
            return None
        lines = ['| ' + ' | '.join(grid[0]) + ' |', '|' + ' --- |' * len(grid[0])]
        lines += ['| ' + ' | '.join(row) + ' |' for row in grid[1:]]
        return '\n'.join(lines)

    def html_table(self, el: Tag, rows: list[Tag], caption: Tag | None) -> str:
        lines = ['<table>']
        if caption is not None:
            lines.append(f'<caption>{self.html_children(caption)}</caption>')
        for row in rows:
            cells = []
            for cell in row.find_all(['td', 'th'], recursive=False):
                attrs = ''.join(f' {key}="{escape_attr(cell[key])}"' for key in ('colspan', 'rowspan', 'scope')
                                if cell.get(key))
                align = (cell.get('align') or '') + (cell.get('style') or '') + ' '.join(classes_of(cell))
                if 'center' in align:
                    attrs += ' align="center"'
                cells.append(f'<{cell.name}{attrs}>{self.html_children(cell).strip()}</{cell.name}>')
            lines.append('<tr>' + ''.join(cells) + '</tr>')
        lines.append('</table>')
        return '\n'.join(lines)

    # ------------------------------------------------------------------ code

    def code_block(self, el: Tag) -> list[str]:
        text = el.get_text().replace('\r', '').strip('\n')
        if not text.strip():
            return []
        lines = text.split('\n')
        margin = min((len(line) - len(line.lstrip()) for line in lines if line.strip()), default=0)
        text = '\n'.join(line[margin:].rstrip() for line in lines)
        language = 'python' if el.find_parent(class_='python') is not None else 'text'
        longest = max((len(run) for run in re.findall(r'`+', text)), default=0)
        fence = '`' * max(3, longest + 1)
        return [f'{fence}{language}\n{text}\n{fence}']

    # ---------------------------------------------------------------- images

    def image_parts(self, el: Tag) -> tuple[str | None, str, list[str], dict]:
        src = el.get('src') or el.get('data-gifffer') or ''
        path = self.ctx.asset(src) if src else None
        alt = collapse_ws(el.get('alt') or el.get('title') or '').strip()
        classes = [c for c in classes_of(el) if c in IMAGE_CLASSES]
        size = {}
        style = (el.get('style') or '').replace(' ', '').lower()
        for key in ('width', 'height'):
            value = (el.get(key) or '').strip()
            match = re.search(rf'(?:^|;){key}:([0-9.]+(?:px|%|em))', style)
            if match:
                value = match.group(1)
            if re.fullmatch(r'[0-9.]+', value):
                value += 'px'
            if re.fullmatch(r'[0-9.]+(px|%|em)', value):
                size[key] = value
        return path, alt, classes, size

    def block_image(self, el: Tag) -> str:
        path, alt, classes, size = self.image_parts(el)
        if not path:
            return ''
        if not classes and not size and MARKDOWN_SAFE_PATH.fullmatch(path):
            return self.markdown_image(path, alt)
        # Directive options are read as YAML, so the alt text is quoted.
        options = {'alt': json.dumps(alt, ensure_ascii=False) if alt else None,
                   'class': ' '.join(classes) or None, **size}
        lines = [f'```{{image}} {path}'] + [f':{key}: {value}' for key, value in options.items() if value] + ['```']
        return '\n'.join(lines)

    def inline_image(self, el: Tag) -> str:
        path, alt, classes, size = self.image_parts(el)
        if not path:
            return ''
        if not classes and not size and MARKDOWN_SAFE_PATH.fullmatch(path):
            return self.markdown_image(path, alt)
        return self.html_image(path, alt, classes, size)

    def markdown_image(self, path: str, alt: str) -> str:
        alt = alt.replace('\\', '\\\\').replace('[', '\\[').replace(']', '\\]')
        return f'![{alt}]({link_destination(path)})'

    def html_image(self, path: str, alt: str, classes: list[str], size: dict) -> str:
        attrs = f'src="{escape_attr(path)}" alt="{escape_attr(alt)}"'
        if classes:
            attrs += f' class="{" ".join(classes)}"'
        for key, value in size.items():
            attrs += f' {key}="{value.removesuffix("px")}"'
        return f'<img {attrs}>'

    # ---------------------------------------------------------------- inline

    def plain_text(self, el: Tag) -> str:
        """The text of EL for places that take no markup (titles)."""
        clone_text = []
        for node in el.descendants:
            if isinstance(node, Comment):
                continue
            if isinstance(node, NavigableString):
                clone_text.append(str(node))
            elif node.name == 'span' and 'snap' in classes_of(node) and not node.get_text().strip().endswith('!'):
                clone_text.append('!')
        text = collapse_ws(''.join(clone_text)).strip()
        return re.sub(r'\bsnap!', 'Snap!', text)

    def inline_text(self, nodes) -> str:
        """Render inline nodes as one line of Markdown (<br> = line break)."""
        text = self.inline(nodes)
        text = re.sub(rf'[ ]*(?:{BR}[ ]*)+', BR, text)
        text = re.sub(rf'^(?:{BR})+|(?:{BR})+$', '', text.strip())
        text = re.sub(r' {2,}', ' ', text.replace(BR, '\\\n')).strip()
        # Literal `{word}` directly before a code span would be read as a role.
        return re.sub(r'(\{[\w:-]+\})(?=`)', r'\\\1', text)

    def inline(self, nodes) -> str:
        return ''.join(self.inline_node(node) for node in nodes)

    def neighbor_char(self, el: Tag, direction: str) -> str:
        sibling = el.previous_sibling if direction == 'before' else el.next_sibling
        while isinstance(sibling, Comment):
            sibling = sibling.previous_sibling if direction == 'before' else sibling.next_sibling
        if sibling is None:
            return ' '
        if isinstance(sibling, NavigableString):
            text = str(sibling)
            char = (text[-1:] if direction == 'before' else text[:1]) or ' '
            return ' ' if char.isspace() else char
        if sibling.name in ('em', 'i', 'strong', 'b'):
            return '*'  # delimiter runs side by side are ambiguous
        if sibling.name == 'br':
            return ' '
        return '.'  # links, images and code all begin and end with punctuation

    def emphasis(self, el: Tag, marker: str, tag: str) -> str:
        inner = self.inline(el.children)
        stripped = inner.strip()
        if not stripped or stripped == BR:
            return inner
        lead = inner[:len(inner) - len(inner.lstrip())]
        trail = inner[len(inner.rstrip()):]
        before = ' ' if lead else self.neighbor_char(el, 'before')
        after = ' ' if trail else self.neighbor_char(el, 'after')
        opens = not is_punctuation(stripped[0]) or before == ' ' or (is_punctuation(before) and before != '*')
        closes = not is_punctuation(stripped[-1]) or after == ' ' or (is_punctuation(after) and after != '*')
        if before == '*' or after == '*' or BR in stripped:
            opens = False
        if opens and closes:
            return f'{lead}{marker}{stripped}{marker}{trail}'
        return f'{lead}<{tag}>{stripped}</{tag}>{trail}'

    def inline_node(self, node) -> str:
        if isinstance(node, Comment):
            return ''
        if isinstance(node, NavigableString):
            return escape_text(collapse_ws(str(node)))
        name = node.name
        classes = classes_of(node)
        if name in SKIPPED_TAGS:
            return ''
        if name == 'br':
            return BR
        if name == 'img':
            return self.inline_image(node)
        if name == 'a':
            return self.link(node)
        if name in ('em', 'i'):
            if 'color-swatch' in classes and node.get('data-color'):
                return f'<span class="color-swatch" style="background-color: {escape_attr(node["data-color"])}"></span>'
            # Snap<em>!</em>: the plugin italicizes the "!" of every "Snap!".
            if node.get_text() == '!' and self.neighbor_char(node, 'before').lower() == 'p':
                return '!'
            return self.emphasis(node, '*', 'em')
        if name in ('strong', 'b'):
            return self.emphasis(node, '**', 'strong')
        if name in ('code', 'tt', 'samp') or (name == 'pre' and 'inline' in classes):
            return code_span(node.get_text())
        if name == 'pre':
            return code_span(node.get_text())
        if name == 'var':
            return role('var', node.get_text())
        if name == 'kbd':
            return role('kbd', node.get_text())
        if name in ('sub', 'sup'):
            inner = node.get_text()
            return role(name, inner) if inner.strip() and not node.find(True) else \
                f'<{name}>{self.inline(node.children)}</{name}>'
        if name == 'small':
            inner = self.inline(node.children)
            return f'<span class="small">{inner}</span>' if inner.strip() else inner
        if name == 'u':
            inner = self.inline(node.children)
            return f'<u>{inner}</u>' if inner.strip() else inner
        if name in ('s', 'strike', 'del'):
            inner = self.inline(node.children).strip()
            return f'~~{inner}~~' if inner else ''
        if name == 'span':
            return self.span(node, classes)
        # Anything else (font, big, label, table cells reached inline...).
        return self.inline(node.children)

    def span(self, node: Tag, classes: list[str]) -> str:
        if 'snap' in classes:
            text = collapse_ws(node.get_text()).strip()
            return 'Snap!' if text.lower() in ('snap', 'snap!') else escape_text(text.capitalize() + '!')
        if 'katex' in classes or 'katex-inline' in classes:
            return f'${collapse_ws(node.get_text()).strip()}$'
        if 'katex-block' in classes:
            return f'$${collapse_ws(node.get_text()).strip()}$$'
        if 'visually-hidden' in classes:
            return ''
        for cls, name in DEV_ROLES.items():
            if cls in classes:
                return role(name, node.get_text())
        inner = self.inline(node.children)
        if not inner.strip():
            anchor = self.ctx.anchor(node.get('id') or '') if node.get('id') else None
            return role('anchor', anchor) if anchor else inner
        parent = node.parent
        if not classes and parent is not None and 'dialogue' in classes_of(parent.parent or parent) \
                and node.find_previous_sibling() is None:
            # In a "Thinking Out Loud" box each line starts with who is speaking.
            return self.strong(inner.strip()) + ' '
        overlay = node.find_parent(class_=['saveAs', 'newProject']) is not None
        kept = [c for c in classes if c not in DROPPED_CLASSES and (c != 'text' or overlay)]
        style = collapse_ws(node.get('style') or '').strip()
        if not re.search(r'color|background|font|decoration', style):
            style = ''  # alignment and spacing mean nothing on inline text
        if not kept and not style:
            return inner
        attrs = (f' class="{" ".join(kept)}"' if kept else '') + (f' style="{escape_attr(style)}"' if style else '')
        return f'<span{attrs}>{inner}</span>'

    def link(self, node: Tag) -> str:
        classes = classes_of(node)
        toggle = node.get('data-bjc-toggle')
        if toggle == 'solo':
            return ''
        inner = self.inline(node.children)
        if toggle or 'back-to-top' in classes:
            return inner if toggle else ''
        out = ''
        name = node.get('name') or node.get('id')
        label = self.ctx.anchor(name) if name else None
        if label:
            out = role('anchor', label)
        href = (node.get('href') or '').strip()
        if not inner.replace('&nbsp;', ' ').strip():
            return out  # an empty <a name="..."> marks a place; it has no text
        if not href:
            return out + inner
        target = self.ctx.link(href, classes)
        if target is None:
            # "Back to top" links have nowhere to go; the theme has its own.
            return out if href.lower() == '#top' else out + inner
        lead = inner[:len(inner) - len(inner.lstrip())]
        trail = inner[len(inner.rstrip()):]
        text = inner.strip().replace(BR, ' ')
        return f'{out}{lead}[{text}]({link_destination(target)}){trail}'

    # ------------------------------------------------------- raw HTML output

    def html_children(self, el: Tag) -> str:
        return ''.join(self.html(child) for child in el.children)

    def html(self, node) -> str:
        """Serialize NODE as HTML for the few places Markdown cannot reach.

        MyST parses raw HTML into the same tree as Markdown, so links and
        images still need their new paths; markup it would drop is simplified.
        """
        if isinstance(node, Comment):
            return ''
        if isinstance(node, NavigableString):
            return html.escape(collapse_ws(str(node)), quote=False)
        name = node.name
        classes = classes_of(node)
        if name in SKIPPED_TAGS or set(classes) & (set(DEV_DIRECTIVES) | set(DEV_ROLES)):
            return ''
        if name == 'img':
            path, alt, image_classes, size = self.image_parts(node)
            return self.html_image(path, alt, image_classes, size) if path else ''
        if name == 'a':
            inner = self.html_children(node)
            href = (node.get('href') or '').strip()
            target = self.ctx.link(href, classes) if href else None
            if node.get('data-bjc-toggle') or target is None or not inner.strip():
                return inner
            return f'<a href="{escape_attr(target)}">{inner}</a>'
        if name == 'br':
            return '<br>'
        if name == 'pre' and 'inline' in classes or name in ('var', 'tt', 'samp'):
            return f'<code>{html.escape(node.get_text(), quote=False)}</code>'
        if name == 'pre':
            return f'<pre><code class="language-text">{html.escape(node.get_text(), quote=False)}</code></pre>'
        if name == 'span' and 'snap' in classes:
            return 'Snap!'
        if name in ('em', 'i') and node.get_text() == '!':
            return '!'
        inner = self.html_children(node)
        if name in ('b', 'i'):
            name = {'b': 'strong', 'i': 'em'}[name]
        if name in ('strong', 'em', 'code', 'sub', 'sup', 'u', 'p', 'ul', 'li', 'blockquote', 'kbd'):
            return f'<{name}>{inner}</{name}>'
        if name == 'ol':
            start = f' start="{escape_attr(node["start"])}"' if node.get('start') else ''
            return f'<ol{start}>{inner}</ol>'
        if name in ('div', 'span'):
            kept = [c for c in classes if c not in DROPPED_CLASSES]
            return f'<{name} class="{" ".join(kept)}">{inner}</{name}>' if kept else (
                f'<div>{inner}</div>' if name == 'div' else inner)
        if name in ('video', 'audio'):
            src = self.ctx.asset(node.get('src') or '') if node.get('src') else None
            return f'<{name} controls src="{escape_attr(src)}"></{name}>' if src else inner
        if name == 'table':
            rows = [row for row in node.find_all('tr') if row.find_parent('table') is node]
            return self.html_table(node, rows, node.find('caption'))
        return inner
