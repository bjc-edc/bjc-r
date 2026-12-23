# The BJC books

This folder holds the BJC curriculum as [Jupyter Book 2](https://jupyterbook.org)
projects. Jupyter Book 2 is built on [MyST Markdown](https://mystmd.org): pages
are Markdown files, and a book is a folder with a `myst.yml` that lists them.

There are four courses. CSP is also translated into Spanish, and a book is in
one language, so there are five books:

| Course | Book | Built from |
| --- | --- | --- |
| BJC CSP | `csp/` | `course/bjc4nyc.html` |
| BJC CSP (Español) | `csp-es/` | `course/bjc4nyc.es.html` |
| BJC CSP Teacher Guide | `csp-teacher/` | `course/bjc4nyc_teacher.html` |
| BJC Sparks | `sparks/` | `course/sparks.html` |
| BJC Sparks Teacher Guide | `sparks-teacher/` | `course/sparks-teacher.html` |

`_shared/` holds what every book uses: the BJC plugin (`bjc-core.mjs`), the
stylesheet (`bjc.css`), the footer (`footer.md`) and the logo.

> [!IMPORTANT]
> The books are generated from the llab pages in `cur/`, `sparks/` and `topic/`
> by `utilities/jupyterbook/convert.py`. **Until the llab pages are retired,
> edit those and run the converter again** — it overwrites every `.md` file
> and `myst.yml` here. Once the llab pages are retired, delete the converter
> and edit the Markdown directly.

## Building

You need Python 3.11 and Node.js 22 or newer.

```sh
pip install -r utilities/jupyterbook/requirements.txt

# Build all five books into _site/ and preview them at
# http://localhost:8000/bjc-r/courses/
python utilities/jupyterbook/build.py --serve

# Build one book
python utilities/jupyterbook/build.py --only sparks --serve
```

`build.py` runs `jupyter book build --html` in each book with the URL the book
will be served from, then assembles `_site/`:

| In `_site/` | What it is |
| --- | --- |
| `courses/index.html` | The list of courses |
| `courses/<book>/` | A built book |
| `prog/`, `sparks/prog/` | The Snap<em>!</em> projects that pages open |
| `cur/`, `sparks/`, `topic/`, `course/` | A redirect from every llab URL to the page's new address |

To work on one book with live reload, run Jupyter Book in its folder:

```sh
cd books/csp
jupyter book start
```

Links to other books then point at the published site; everything else works.

### Publishing somewhere else

A book has to know its own address. The default is the `courses_url` in
`utilities/jupyterbook/courses.yml`. For any other address, such as a fork on
GitHub Pages, say so when building:

```sh
python utilities/jupyterbook/build.py --courses-url https://USER.github.io/bjc-r/courses
```

### Author notes

`todo` and `comment` boxes and the `ap-standard` / `csta-standard` tags are
notes for authors. They are left out of the site unless you ask for them:

```sh
python utilities/jupyterbook/build.py --dev-notes --serve
```

## URLs

A page's URL comes from its path. MyST drops leading numbers and lowercases:

```
books/csp/1-introduction/2-gossip-and-greet/5-if-else.md
      →  /bjc-r/courses/csp/introduction/gossip-and-greet/if-else
```

An `index.md` is the page for its folder, which is how each unit gets its
overview page (`1-introduction/index.md` → `/courses/csp/introduction`).
Two files in a folder must not differ only in their leading number; the
converter and `build.py` both stop if that happens.

`legacy-urls.json` records the llab path each page came from. `build.py`
turns it into the redirects.

## Writing pages

Pages are ordinary MyST Markdown. The [MyST guide](https://mystmd.org/guide)
covers headings, lists, tables, images, math, dropdowns and so on. The BJC
plugin adds the following.

### Boxes

```markdown
:::{for-you-to-do}
1. Open your project.
2. Click the script.
:::
```

| Directive | Box |
| --- | --- |
| `for-you-to-do` | Green: the numbered steps students do |
| `if-time` | Blue, collapsed: "If There Is Time…" |
| `take-it-further` | Purple, collapsed: "Take It Further…" |
| `take-note` | Orange border: read this |
| `learn` | Pink: "On this page, you will…" |
| `vocab` | Gray: vocabulary, labeled "Vocabulary" |
| `ap-exam` | Gray: labeled "On the AP Exam" |
| `at-work` | Orange: "Computer Scientists @ Work" |
| `dialogue` | Blue border: "Thinking Out Loud" |
| `sidenote` | Yellow, beside the text |
| `endnote` | Yellow, full width |

The labels are added for you, in the language of the book. `vocab`, `ap-exam`,
`at-work` and `sidenote` sit beside the text by default; give them
`:size: big` for a wider box or `:size: full` for the full width. Add
`:open:` to `if-time` or `take-it-further` to start them expanded.

A box inside a box needs a longer fence on the outside:

```markdown
::::{take-note}
:::{endnote}
Inner box.
:::
::::
```

### Self-check questions

```markdown
::::{self-check}
:standard: AAP-3.E

Which expression simulates rolling a die?

:::{choice} `RANDOM(1, 6)`
:correct:

Correct! Each face is equally likely.
:::

:::{choice} `RANDOM(1, 12)`
A die has six faces.
:::
::::
```

Each `choice` is an answer; its body is the feedback a student sees on
choosing it. Mark every right answer with `:correct:`. If an answer does not
fit on one line (a code block, a picture on its own line), leave the line
after `{choice}` empty, write the answer in the body and put the feedback in
a nested `{feedback}`.

### Snap<em>!</em>

- Write `Snap!`. The plugin italicizes the exclamation point everywhere.
- `` {var}`score` `` shows a variable name the way Snap<em>!</em> colors it.
- Pictures of blocks are plain images: `![say (hello)](../../../img/blocks/say.png)`.
  Paths are relative to the page, and the images stay in `img/`. Always
  write alt text.
- For a picture that needs a class or a size, use the `image` directive:

  ````markdown
  ```{image} ../../../img/1-introduction/script.png
  :alt: "when flag clicked: say (hello)"
  :class: indent
  ```
  ````

  `indent`, `noshadow`, `imageRight` and `imageLeft` are the classes to know.
- A link that opens a project in Snap<em>!</em>:
  `[Open the starter project](snap:prog/1-introduction/U1L1-ClickAlonzo.xml)`.

### Links

- To a page in the same book, link to its file: `[Pair Programming](1-pair-programming.md)`.
- To a place on a page, put `` {anchor}`my-label` `` there and link to
  `page.md#my-label`. Name the file even when the link is on the same page.
- To a page in another book, use `course:` and the page's URL in that book:
  `[the student page](course:csp/introduction/gossip-and-greet/if-else)`.

### Author notes

```markdown
:::{todo}
Rewrite this once the new block ships. --MF, 3/4/27
:::

{ap-standard}`AAP-2.B.3, AAP-2.B.4`
```

`todo`, `comment`, `{ap-standard}` and `{csta-standard}` are only built with
`--dev-notes`.

## Look and feel

The books use the stock Jupyter Book theme (`book-theme`), restyled by
`_shared/bjc.css` to look like the BJC site. There is no forked theme and no
JavaScript to maintain.

- **Colors and type.** The navy header, the link and code colors and the
  Work Sans typeface are set at the top of `bjc.css`, mostly by giving the
  theme's own `--myst-color-*` variables BJC's values. Work Sans is embedded
  in the stylesheet; the last rule in the file says how it was made.
- **The left-hand navigation shows one unit at a time.** Inside a unit you
  see that unit's labs and pages. The first entry (`‹ BJC`) goes back to the
  book's home page, which lists every unit, and the **Units** menu in the
  header jumps straight to another one. This is a rule in `bjc.css`
  ("left navigation"); delete it to show the whole book again.
- **The header menus** (`site.nav` in each `myst.yml`) are written by the
  converter from the table of contents: the units, and under **More** the
  top-level pages that are not units.
- **The footer** is `_shared/footer.md`, shown at the bottom of every page of
  every book.
- **Dark mode** is the theme's. The BJC boxes stay light-colored cards in it.

## Adding a page

1. Create the `.md` file in the lab's folder. Start it with `# The Page Title`.
2. Add it to the `toc` in the book's `myst.yml`, under its lab.
3. Link to it from the unit's `index.md`.

A new unit also goes in `site.nav` in `myst.yml`, so that it shows up in the
**Units** menu.

## What is different from llab

- **Self-check questions** have no "Check Answer" button. Choosing an answer
  opens its feedback, marked correct or incorrect.
- **Animated GIFs** play on their own; llab's click-to-play is gone.
- **Navigation, search, the page outline and dark mode** come from the
  Jupyter Book theme, styled to match (see [Look and feel](#look-and-feel)).
  The page title is at the top of the page rather than in the header, and
  llab's language menu and teacher-guide feedback button are not carried
  over.
- **Unit vocabulary, exam and self-check summary pages** are converted from
  the pages the Ruby build tools generated. Nothing regenerates them from the
  Markdown yet.
- **Legacy courses** (`berkeley_bjc`, `original_bjc`, `pd_bjc`, `non-ap`,
  `mini17`...) are not converted.
