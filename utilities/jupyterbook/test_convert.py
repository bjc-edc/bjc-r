"""Tests for the llab-to-Jupyter-Book converter.

    python -m unittest discover -s utilities/jupyterbook

They cover the pieces that are easy to get subtly wrong: the URL MyST will
give a page, reading ``.topic`` files, and how each llab idiom is written in
MyST. They do not run Jupyter Book; build.py checks the built site.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parent))

from html2myst import HtmlToMyst, PageContext  # noqa: E402
from slugs import find_collisions, page_slug  # noqa: E402
from topics import parse_topic, topic_to_html  # noqa: E402


class StubContext(PageContext):
    """Pages live next to each other and images keep their paths."""

    def __init__(self, anchors=()):
        self.anchors = set(anchors)

    def link(self, href, classes):
        if href.startswith('#'):
            return f'page.md{href}' if href[1:] in self.anchors else None
        if 'run' in classes:
            return f'snap:{href.lstrip("/")}'
        return href.replace('.html', '.md')

    def asset(self, src):
        return src.lstrip('/')

    def include(self, path):
        return None

    def anchor(self, name):
        return name.lower() if name in self.anchors else None


def convert(html_text: str, anchors=()) -> str:
    body = BeautifulSoup(html_text, 'html5lib').body
    return HtmlToMyst(StubContext(anchors)).convert(body)[1].strip()


class SlugTest(unittest.TestCase):
    def test_leading_numbers_are_dropped_from_every_segment(self):
        self.assertEqual(page_slug('1-introduction/2-gossip-and-greet/5-if-else.md'),
                         'introduction/gossip-and-greet/if-else')

    def test_index_is_the_folder_itself(self):
        self.assertEqual(page_slug('1-introduction/index.md'), 'introduction')
        self.assertEqual(page_slug('index.md'), '')

    def test_case_and_punctuation(self):
        self.assertEqual(page_slug('U1/lab-pages/AP_create-task.md'), 'u1/lab-pages/ap-create-task')

    def test_slugs_are_cut_at_fifty_characters(self):
        self.assertEqual(len(page_slug('a' * 80 + '.md')), 50)

    def test_names_that_are_only_a_number_are_kept(self):
        self.assertEqual(page_slug('2024-notes.md'), '2024-notes')
        self.assertEqual(page_slug('07.md'), '07')

    def test_collisions_are_reported(self):
        self.assertEqual(find_collisions(['lab/1-intro.md', 'lab/2-intro.md', 'lab/other.md']),
                         {'lab/intro': ['lab/1-intro.md', 'lab/2-intro.md']})


TOPIC = """title: Unit 1: Introduction
{
heading: Lab 1: Click Alonzo
\traw-html: <img src="/bjc-r/img/alonzo.png" alt="Alonzo">
\tresource: Programming a Game [/bjc-r/cur/programming/1/1-start.html]
\tquiz:Saving [/bjc-r/cur/programming/1/2-save.html] // a comment
heading: Teacher Guides
\tresource: Lab 1 [/bjc-r/cur/tg/1.html]
\traw-html: <ul><li>1-2 days</li></ul>
}
"""


class TopicTest(unittest.TestCase):
    def setUp(self):
        self.topic = parse_topic('topic/unit.topic', TOPIC)

    def test_title_sections_and_pages(self):
        self.assertEqual(self.topic.title, 'Unit 1: Introduction')
        self.assertEqual([section.title for section in self.topic.sections], ['Lab 1: Click Alonzo', 'Teacher Guides'])
        self.assertEqual([page.url for page in self.topic.pages()],
                         ['/bjc-r/cur/programming/1/1-start.html', '/bjc-r/cur/programming/1/2-save.html',
                          '/bjc-r/cur/tg/1.html'])

    def test_a_list_after_a_page_is_nested_under_it(self):
        markdown = convert(topic_to_html(self.topic))
        self.assertIn('- [Lab 1](/bjc-r/cur/tg/1.md)\n\n  - 1-2 days', markdown)

    def test_raw_html_is_kept_between_the_links(self):
        markdown = convert(topic_to_html(self.topic))
        self.assertIn('![Alonzo](bjc-r/img/alonzo.png)', markdown)
        self.assertIn('- [Programming a Game](/bjc-r/cur/programming/1/1-start.md)', markdown)


class PageTest(unittest.TestCase):
    def test_first_h2_is_the_page_title(self):
        self.assertEqual(convert('<h2>Adding <code>Gossip</code></h2><h3>Next</h3><p>Text</p>'),
                         '# Adding `Gossip`\n\n## Next\n\nText')

    def test_boxes_become_directives(self):
        self.assertEqual(convert('<div class="forYouToDo"><ol><li>One</li><li>Two</li></ol></div>'),
                         ':::{for-you-to-do}\n1. One\n2. Two\n:::')
        self.assertEqual(convert('<div class="vocabFullWidth"><p>A <strong>list</strong>.</p></div>'),
                         ':::{vocab}\n:size: full\n\nA **list**.\n:::')

    def test_nested_directives_get_longer_fences(self):
        markdown = convert('<div class="takeNote"><div class="endnote">Deep</div></div>')
        self.assertEqual(markdown, '::::{take-note}\n:::{endnote}\nDeep\n:::\n::::')

    def test_author_notes(self):
        self.assertEqual(convert('<div class="todo">Fix this. --MF</div>'), ':::{todo}\nFix this. --MF\n:::')
        self.assertEqual(convert('<div class="ap-standard">AAP-3.E</div>'), '{ap-standard}`AAP-3.E`')

    def test_list_numbering_and_lettering(self):
        self.assertEqual(convert('<ol start="5"><li>Five</li><li>Six</li></ol>'), '5. Five\n6. Six')
        self.assertEqual(convert('<ol type="A"><li>First</li></ol>'),
                         ':::{div}\n:class: list-upper-alpha\n\n1. First\n:::')

    def test_snap_is_written_plainly(self):
        self.assertEqual(convert('<p>Open Snap<em>!</em> and <span class="snap">snap</span>.</p>'),
                         'Open Snap! and Snap!.')

    def test_emphasis_markdown_cannot_express_falls_back_to_html(self):
        self.assertEqual(convert('<p>a <em>b</em> c</p>'), 'a *b* c')
        self.assertEqual(convert('<p>BJC<em>!</em></p>'), 'BJC<em>!</em>')
        self.assertEqual(convert('<p><strong>On this page, </strong>you learn.</p>'), '**On this page,** you learn.')

    def test_text_that_looks_like_markup_is_escaped(self):
        self.assertEqual(convert('<p>2 * 3 &lt; 7 costs $5 [sic]</p>'), '2 \\* 3 \\< 7 costs \\$5 \\[sic\\]')
        self.assertEqual(convert('<p>1. not a list</p>'), '\\1. not a list')

    def test_code(self):
        self.assertEqual(convert('<div>Use <pre class="inline">RANDOM(1, 10)</pre> or <var>score</var>.</div>'),
                         'Use `RANDOM(1, 10)` or {var}`score`.')
        self.assertEqual(convert('<div class="python"><pre><code>\nx = 1\n</code></pre></div>'),
                         ':::{python-preview}\n```python\nx = 1\n```\n:::')

    def test_images(self):
        inline = convert('<p>The <img class="inline" src="/img/a.png" alt="say [hi]" title="x"> block.</p>')
        self.assertEqual(inline, 'The ![say \\[hi\\]](img/a.png) block.')
        self.assertEqual(convert('<p>A <img class="inline nopadtb" src="/img/a.png" alt="a" height="20"> block.</p>'),
                         'A <img src="img/a.png" alt="a" class="nopadtb" height="20"> block.')
        self.assertEqual(convert('<p>Look:<br><img class="indent" src="/img/b c.png" alt="a: b"></p>'),
                         'Look:\n\n```{image} img/b c.png\n:alt: "a: b"\n:class: indent\n```')

    def test_run_links_open_snap(self):
        self.assertEqual(convert('<p><a class="run" href="/prog/x.xml">Open</a></p>'), '[Open](snap:prog/x.xml)')

    def test_collapse_becomes_dropdown(self):
        markdown = convert('<div><a href="#hint" data-bs-toggle="collapse">A <em>hint</em></a>'
                           '<div id="hint" class="collapse"><p>Look closer.</p></div></div>')
        self.assertEqual(markdown, ':::{dropdown} A *hint*\nLook closer.\n:::')

    def test_anchors_are_kept_only_when_linked_to(self):
        page = '<p><a href="#a1">Jump</a></p><h3>Part<a name="a1" class="anchor">&nbsp;</a></h3><p id="unused">x</p>'
        self.assertEqual(convert(page, anchors={'a1'}), '[Jump](page.md#a1)\n\n{anchor}`a1`\n\n## Part\n\nx')
        self.assertEqual(convert(page), 'Jump\n\n## Part\n\nx')

    def test_math(self):
        self.assertEqual(convert('<p>Half is <span class="katex">\\frac{1}{2}</span>.</p>'), 'Half is $\\frac{1}{2}$.')

    def test_simple_table_is_a_pipe_table(self):
        table = '<table class="bordered"><tr><th>A</th><th>B</th></tr><tr><td>1</td><td><code>x|y</code></td></tr></table>'
        self.assertEqual(convert(table),
                         ':::{div}\n:class: bjc-table bordered\n\n| A | B |\n| --- | --- |\n| 1 | `x\\|y` |\n:::')

    def test_other_tables_stay_html(self):
        table = '<table><tr><th scope="row">A</th><td colspan="2">wide <a href="p.html">link</a></td></tr></table>'
        self.assertIn('<tr><th scope="row">A</th><td colspan="2">wide <a href="p.md">link</a></td></tr>', convert(table))


QUIZ = """
<div class="assessment-data" type="multiplechoice" identifier="q1">
  <div class="prompt"><div class="ap-standard">AAP-3.E</div>How often?</div>
  <div class="choice" identifier="c1"><div class="text">Half the time</div><div class="feedback">Count again.</div></div>
  <div class="choice" identifier="c2"><div class="text"><pre>a\nb</pre></div><div class="feedback">Correct!</div></div>
  <div class="responseDeclaration" identifier="r1"><div class="correctResponse" identifier="c2"></div></div>
</div>
"""


class QuizTest(unittest.TestCase):
    def setUp(self):
        self.markdown = convert(QUIZ)

    def test_question_and_standard(self):
        self.assertTrue(self.markdown.startswith(':::::{self-check}\n:standard: "AAP-3.E"\n\nHow often?'))

    def test_one_line_answer_is_the_argument(self):
        self.assertIn(':::{choice} Half the time\nCount again.\n:::', self.markdown)

    def test_block_answer_uses_feedback_and_marks_correct(self):
        self.assertIn('::::{choice}\n:correct:\n\n```text\na\nb\n```\n\n:::{feedback}\nCorrect!\n:::\n::::', self.markdown)


if __name__ == '__main__':
    unittest.main()
