/**
 * The BJC plugin for Jupyter Book 2 (MyST).
 *
 * It gives the curriculum its own vocabulary on top of MyST Markdown:
 *
 *   Boxes        :::{for-you-to-do}  :::{if-time}  :::{take-it-further}
 *                :::{take-note}  :::{learn}  :::{vocab}  :::{ap-exam}
 *                :::{at-work}  :::{dialogue}  :::{sidenote}  :::{endnote}
 *   Quizzes      ::::{self-check} with one :::{choice} per answer
 *   Author notes :::{todo}  :::{comment}  :::{python-preview}
 *                {ap-standard}`...`  {csta-standard}`...`
 *   Inline       {var}`name`  {anchor}`label`
 *   Links        [text](course:csp/page) to a page in another BJC book
 *                [text](snap:prog/file.xml) to open a project in Snap!
 *
 * Everything is turned into nodes the stock book theme already renders
 * (div, details, span...), styled by bjc.css. There is no client-side
 * JavaScript. books/README.md documents each directive for authors.
 *
 * A book loads bjc.mjs (English) or bjc.es.mjs (Spanish); both call
 * makePlugin() below with the language for the generated labels.
 */

import fs from 'node:fs';

const LABELS = {
  en: {
    vocab: 'Vocabulary',
    exam: 'On the AP Exam',
    atwork: 'Computer Scientists @ Work',
    dialogue: 'Thinking Out Loud',
    ifTime: 'If There Is Time…',
    takeItFurther: 'Take It Further…',
    selfCheck: 'Self-Check Question',
    selfCheckHint: 'Choose an answer to check it.',
    correct: 'Correct.',
    incorrect: 'Incorrect.',
  },
  es: {
    vocab: 'Vocabulario',
    exam: 'En el examen AP',
    atwork: 'Científicos informáticos en el trabajo',
    dialogue: 'Pensando en voz alta',
    ifTime: 'Si hay tiempo…',
    takeItFurther: 'Llevándolo más allá',
    selfCheck: 'Autoevaluación',
    selfCheckHint: 'Elige una respuesta para comprobarla.',
    correct: 'Correcto.',
    incorrect: 'Incorrecto.',
  },
};

/**
 * Each box directive: the CSS class it gets (per `:size:` where the box
 * comes in more than one width), the label printed at its top, and whether
 * it starts out collapsed. The class names are the ones the llab pages used,
 * so bjc.css can keep the styles authors already know.
 */
const BOXES = {
  'for-you-to-do': { classes: { default: 'forYouToDo' } },
  'take-note': { classes: { default: 'takeNote' } },
  learn: { classes: { default: 'learn' } },
  endnote: { classes: { default: 'endnote' } },
  sidenote: { classes: { default: 'sidenote', big: 'sidenoteBig' } },
  dialogue: { classes: { default: 'dialogue' }, label: 'dialogue' },
  vocab: { classes: { default: 'vocab', big: 'vocabBig', full: 'vocabFullWidth' }, label: 'vocab' },
  'ap-exam': { classes: { default: 'exam', big: 'examBig', full: 'examFullWidth' }, label: 'exam' },
  'at-work': { classes: { default: 'atwork', full: 'atworkFullWidth' }, label: 'atwork' },
  'if-time': { classes: { default: 'ifTime' }, label: 'ifTime', collapsed: true },
  'take-it-further': { classes: { default: 'takeItFurther' }, label: 'takeItFurther', collapsed: true },
};

/** Notes for other authors, left out of the built site unless BJC_DEV_NOTES=1. */
const AUTHOR_NOTES = { todo: 'todo', comment: 'comment', 'python-preview': 'python' };
const AUTHOR_ROLES = { 'ap-standard': 'ap-standard', 'csta-standard': 'csta-standard' };

const showAuthorNotes = () => ['1', 'true'].includes(process.env.BJC_DEV_NOTES ?? '');

/** courses.yml's `site` settings, written here by utilities/jupyterbook/convert.py. */
function siteConfig() {
  try {
    return JSON.parse(fs.readFileSync(new URL('./site.json', import.meta.url), 'utf8'));
  } catch {
    return {};
  }
}

const text = (value) => ({ type: 'text', value });
const strong = (value) => ({ type: 'strong', children: [text(value)] });
const classNames = (...names) => names.filter(Boolean).join(' ');

/** Put LABEL at the top of a box: on the first line when that line continues
 * it ("Vocabulary: Expressions and Values"), otherwise on a line of its own. */
function withLabel(label, body) {
  const labelNode = { type: 'span', class: 'bjc-box-label', children: [strong(label)] };
  const [first, ...rest] = body;
  const firstText = first?.type === 'paragraph' ? first.children?.[0] : undefined;
  if (firstText?.type === 'text' && /^\s*:/.test(firstText.value)) {
    return [{ ...first, children: [labelNode, ...first.children] }, ...rest];
  }
  return [{ type: 'paragraph', children: [labelNode] }, ...body];
}

function boxDirective(name, spec, labels) {
  return {
    name,
    doc: `A BJC "${name}" box.`,
    body: { type: 'myst', doc: 'The content of the box.' },
    options: {
      size: { type: String, doc: 'For boxes that come in several widths: `big` or `full`.' },
      class: { type: String, doc: 'Extra CSS classes.' },
      open: { type: Boolean, doc: 'For collapsed boxes: start expanded.' },
    },
    run(data) {
      const boxClass = spec.classes[data.options?.size] ?? spec.classes.default;
      const className = classNames('bjc-box', boxClass, data.options?.class);
      const body = data.body ?? [];
      if (spec.collapsed) {
        return [
          {
            type: 'details',
            class: className,
            open: data.options?.open || undefined,
            children: [{ type: 'summary', children: [text(labels[spec.label])] }, ...body],
          },
        ];
      }
      return [{ type: 'div', class: className, children: spec.label ? withLabel(labels[spec.label], body) : body }];
    },
  };
}

function authorNoteDirective(name, className) {
  return {
    name,
    doc: `A note for other authors ("${name}"). Only built when BJC_DEV_NOTES=1.`,
    body: { type: 'myst' },
    run(data) {
      if (!showAuthorNotes()) return [];
      return [{ type: 'div', class: classNames('bjc-author-note', className), children: data.body ?? [] }];
    },
  };
}

function authorNoteRole(name, className) {
  return {
    name,
    doc: `Standards covered here ("${name}"), for authors. Only built when BJC_DEV_NOTES=1.`,
    body: { type: String },
    run(data) {
      if (!showAuthorNotes()) return [];
      return [{ type: 'span', class: classNames('bjc-author-note', className), children: [text(data.body ?? '')] }];
    },
  };
}

/** The answer text of a choice written as blocks: one line for <summary>. */
function flattenToInline(nodes) {
  const out = [];
  nodes.forEach((node) => {
    if (node.type === 'paragraph') {
      if (out.length) out.push({ type: 'break' });
      out.push(...(node.children ?? []));
    } else {
      out.push(node);
    }
  });
  return out;
}

function quizDirectives(labels) {
  const feedback = {
    name: 'feedback',
    doc: 'Inside a `choice` whose answer is written as blocks: what to say when it is chosen.',
    body: { type: 'myst' },
    run(data) {
      return [{ type: 'div', class: 'bjc-feedback', children: data.body ?? [] }];
    },
  };

  const choice = {
    name: 'choice',
    doc: 'One answer to a `self-check` question. The body is the feedback shown when it is chosen.',
    arg: { type: 'myst', doc: 'The answer.' },
    options: { correct: { type: Boolean, doc: 'Marks the right answer(s).' } },
    body: { type: 'myst' },
    run(data) {
      const correct = !!data.options?.correct;
      let answer = data.arg ?? [];
      let response = data.body ?? [];
      if (!answer.length) {
        // No one-line answer: the body holds the answer, then a {feedback}.
        const isFeedback = (node) => node.type === 'div' && node.class === 'bjc-feedback';
        answer = flattenToInline(response.filter((node) => !isFeedback(node)));
        response = response.filter(isFeedback).flatMap((node) => node.children ?? []);
      }
      const verdict = { type: 'span', class: 'bjc-verdict', children: [strong(correct ? labels.correct : labels.incorrect)] };
      const [first, ...rest] = response;
      const body =
        first?.type === 'paragraph'
          ? [{ ...first, children: [verdict, text(' '), ...(first.children ?? [])] }, ...rest]
          : [{ type: 'paragraph', children: [verdict] }, ...response];
      return [
        {
          type: 'details',
          class: classNames('bjc-choice', correct ? 'bjc-correct' : 'bjc-incorrect'),
          children: [{ type: 'summary', children: answer }, ...body],
        },
      ];
    },
  };

  const selfCheck = {
    name: 'self-check',
    doc: 'A multiple-choice question. Put the question in the body, followed by one `choice` per answer.',
    arg: { type: 'myst', doc: 'The question, if it fits on one line.' },
    options: { standard: { type: String, doc: 'The standards the question addresses (for authors).' } },
    body: { type: 'myst' },
    run(data) {
      const header = [
        {
          type: 'paragraph',
          children: [
            { type: 'span', class: 'bjc-box-label', children: [strong(labels.selfCheck)] },
            { type: 'span', class: 'bjc-self-check-hint', children: [text(` ${labels.selfCheckHint}`)] },
          ],
        },
      ];
      if (data.options?.standard && showAuthorNotes()) {
        header.push({
          type: 'paragraph',
          children: [{ type: 'span', class: 'bjc-author-note ap-standard', children: [text(data.options.standard)] }],
        });
      }
      const question = data.arg?.length ? [{ type: 'paragraph', children: data.arg }] : [];
      return [{ type: 'div', class: 'bjc-self-check', children: [...header, ...question, ...(data.body ?? [])] }];
    },
  };

  return [selfCheck, choice, feedback];
}

const varRole = {
  name: 'var',
  doc: 'The name of a Snap! variable, shown the way Snap! colors variables.',
  body: { type: String },
  run(data) {
    return [{ type: 'span', class: 'bjc-var', children: [text(data.body ?? '')] }];
  },
};

const anchorRole = {
  name: 'anchor',
  doc: 'A place on the page that links can point at: [text](page.md#label).',
  body: { type: String },
  run(data) {
    const label = (data.body ?? '').trim();
    return [{ type: 'span', class: 'bjc-anchor', identifier: label, label, html_id: label, children: [] }];
  },
};

/** Visit every node that has children, depth first. */
function walk(node, visit) {
  if (!Array.isArray(node.children)) return;
  visit(node);
  node.children.forEach((child) => walk(child, visit));
}

/** `course:` and `snap:` links. */
function linkTransform(config) {
  const coursesUrl = (process.env.BJC_COURSES_URL ?? config.courses_url ?? '').replace(/\/$/, '');
  const assetsUrl = (process.env.BJC_ASSETS_URL ?? config.legacy_url ?? '').replace(/\/$/, '');
  return {
    name: 'bjc-links',
    doc: 'Resolves course: links to other BJC books and snap: links that open a project in Snap!.',
    stage: 'document',
    plugin: (_options, utils) => (tree) => {
      utils.selectAll('link', tree).forEach((link) => {
        if (link.url?.startsWith('course:')) {
          link.url = `${coursesUrl}/${link.url.slice('course:'.length)}`;
        } else if (link.url?.startsWith('snap:')) {
          link.url = `https://snap.berkeley.edu/snap/snap.html#open:${assetsUrl}/${link.url.slice('snap:'.length)}`;
          link.class = classNames(link.class, 'bjc-run-in-snap');
        }
      });
    },
  };
}

/** Snap! is written with an italic exclamation point. Authors type "Snap!". */
const snapTransform = {
  name: 'bjc-snap-name',
  doc: 'Italicizes the "!" in "Snap!".',
  stage: 'document',
  plugin: () => (tree) => {
    walk(tree, (parent) => {
      if (parent.type === 'emphasis') return;
      parent.children = parent.children.flatMap((child) => {
        if (child.type !== 'text' || !child.value?.includes('Snap!')) return [child];
        const pieces = child.value.split('Snap!');
        const nodes = [];
        pieces.forEach((piece, index) => {
          const last = index === pieces.length - 1;
          const value = last ? piece : `${piece}Snap`;
          if (value) nodes.push(text(value));
          if (!last) nodes.push({ type: 'emphasis', children: [text('!')] });
        });
        return nodes;
      });
    });
  },
};

/** Paragraphs that hold only an {anchor}, or nothing once author notes are
 * left out, should not take up a line on the page. */
const tidyTransform = {
  name: 'bjc-tidy',
  doc: 'Removes empty paragraphs and collapses anchor-only paragraphs.',
  stage: 'document',
  plugin: () => (tree) => {
    const isBlank = (node) => node.type === 'text' && !node.value?.trim();
    walk(tree, (parent) => {
      parent.children = parent.children.flatMap((child) => {
        if (child.type !== 'paragraph') return [child];
        const content = (child.children ?? []).filter((node) => !isBlank(node));
        if (content.length === 0) return [];
        if (content.every((node) => node.type === 'span' && node.class === 'bjc-anchor')) {
          return content.map((anchor) => ({ ...anchor, type: 'div' }));
        }
        return [child];
      });
    });
  },
};

/** The theme lays the top level of a page out as a CSS grid, and a grid
 * ignores `float`. BJC pages float pictures and side boxes beside the text,
 * so the page's content is wrapped in one ordinary block. */
const pageWrapperTransform = {
  name: 'bjc-page-wrapper',
  doc: 'Wraps page content in a div so that floated images and side boxes work.',
  stage: 'document',
  plugin: () => (tree) => {
    const wrap = (parent) => {
      if (!parent.children?.length) return;
      parent.children = [{ type: 'div', class: 'bjc-page', children: parent.children }];
    };
    const blocks = (tree.children ?? []).filter((node) => node.type === 'block');
    if (blocks.length) blocks.forEach(wrap);
    else wrap(tree);
  },
};

export function makePlugin(language = 'en') {
  const labels = LABELS[language] ?? LABELS.en;
  return {
    name: `BJC curriculum (${language})`,
    directives: [
      ...Object.entries(BOXES).map(([name, spec]) => boxDirective(name, spec, labels)),
      ...Object.entries(AUTHOR_NOTES).map(([name, className]) => authorNoteDirective(name, className)),
      ...quizDirectives(labels),
    ],
    roles: [
      varRole,
      anchorRole,
      ...Object.entries(AUTHOR_ROLES).map(([name, className]) => authorNoteRole(name, className)),
    ],
    transforms: [linkTransform(siteConfig()), snapTransform, tidyTransform, pageWrapperTransform],
  };
}
