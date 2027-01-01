/** dev-edit.js
 *
 *  Inline developer edit mode. Loaded only on localhost (see loader.js), and
 *  it only does anything when the page is served by ./run-server, whose edit
 *  API (utilities/dev_edit.py) reads and rewrites the page's source file.
 *
 *  In edit mode you can click any part of a page to:
 *   * leave a note, saved in the HTML as a <div class="todo"> box carrying
 *     the author, the date and any tags;
 *   * edit that element's HTML source directly.
 *  The panel lists every note on the page, and can send them to a GitHub
 *  issue or hand them to an LLM. Each save is also recorded, with a name and
 *  a timestamp, in the edit log the server keeps.
 *
 *  How a click finds its source: in edit mode the page is re-rendered from a
 *  copy of its source in which every tag carries data-dev-src="<offset>",
 *  its position in the file.
 *
 *  Dependencies: library.js, curriculum.js (llab.rebuildPageFromHTML)
 */

(function () {
  'use strict';

  const API = llab.rootURL + '__dev__/';
  const SOURCE_ATTR = 'data-dev-src';
  const NOTE_CLASSES = ['todo', 'comment', 'commentBig'];
  const NOTE_SELECTOR = NOTE_CLASSES.map(name => `.${name}`).join(', ');
  // A note is a <div>, so it goes after the nearest element that a <div> can
  // legally follow, not inside the <strong> or <a> that was clicked.
  const NOTE_ANCHOR_TAGS = new Set(['p', 'div', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'ul', 'ol',
    'dl', 'table', 'pre', 'blockquote', 'section', 'details', 'figure', 'form', 'hr']);
  // Clicks on these still do their normal job when llab (not the page's
  // author) put them there: quiz buttons, disclosure headings, and so on.
  const INTERACTIVE = 'button, input, select, textarea, summary, label';
  const SUGGESTED_TAGS = ['typo', 'wording', 'content', 'accessibility', 'image', 'link',
    'translation', 'bug', 'question'];
  const ACTIVE_KEY = 'bjc-dev-edit-active';
  const AUTHOR_KEY = 'bjc-dev-edit-author';
  // GitHub rejects a new-issue link much longer than this.
  const MAX_ISSUE_BODY = 5500;
  const MAX_PROMPT_CONTEXT = 3000;

  const state = {
    status: null,    // who is editing and where issues go (GET status)
    source: null,    // the current page's source and element map (GET source)
    log: [],         // recorded edits to the current page
    active: false,
    rendering: false,
    selected: new Set(), // source offsets of the notes ticked in the panel
  };
  const ui = {};

  // ---- small helpers -------------------------------------------------

  /** Builds an element: h('button', { class: 'btn', onclick: fn }, 'Save') */
  const h = (tag, attributes, ...children) => {
    let element = document.createElement(tag);
    Object.entries(attributes || {}).forEach(([name, value]) => {
      if (value === false || value === null || value === undefined) { return; }
      if (name.startsWith('on')) {
        element.addEventListener(name.slice(2), value);
      } else {
        element.setAttribute(name, value === true ? '' : value);
      }
    });
    element.append(...children.flat().filter(child => child !== null && child !== undefined));
    return element;
  };

  const escapeHTML = (text) => text.replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/"/g, '&quot;');

  const truncate = (text, length) => text.length > length ? `${text.slice(0, length - 1)}…` : text;

  const formatDate = (iso) => {
    let date = new Date(iso);
    return isNaN(date) ? iso : date.toLocaleString([], { dateStyle: 'medium', timeStyle: 'short' });
  };

  const parseTags = (text) => Array.from(new Set(
    (text || '').split(/[,\s]+/).map(tag => tag.trim().toLowerCase()).filter(Boolean)));

  const author = () => localStorage.getItem(AUTHOR_KEY) ||
    (state.status && state.status.user.name) || '';

  const api = (method, action, data) => {
    let options = { method, headers: { 'X-BJC-Dev': '1' } };
    if (data) {
      options.headers['Content-Type'] = 'application/json';
      options.body = JSON.stringify(data);
    }
    return fetch(API + action, options).then(response =>
      response.json().catch(() => ({})).then(payload => {
        if (!response.ok) {
          throw new Error(payload.error || `The edit server returned ${response.status}.`);
        }
        return payload;
      }));
  };

  const toast = (message, isError) => {
    ui.toast.textContent = message;
    ui.toast.classList.toggle('dev-edit-toast-error', !!isError);
    ui.toast.hidden = false;
    clearTimeout(toast.timer);
    toast.timer = setTimeout(() => { ui.toast.hidden = true; }, isError ? 8000 : 3500);
  };

  // ---- the page's source ---------------------------------------------

  const element = (start) => state.source.elements[start];
  const sourceOf = (start) => state.source.text.slice(start, element(start).end);

  /** The whitespace that indents the line `offset` is on. */
  const indentAt = (offset) => {
    let text = state.source.text,
      lineStart = text.lastIndexOf('\n', offset - 1) + 1;
    return text.slice(lineStart, offset).match(/^[ \t]*/)[0];
  };

  /** Where a note about the element at `start` belongs: after its block. */
  const noteAnchor = (start) => {
    for (let at = start; at !== null && at !== undefined; at = element(at).parent) {
      if (NOTE_ANCHOR_TAGS.has(element(at).tag)) { return at; }
    }
    return start;
  };

  /** The element just before `start` inside the same parent, if any. */
  const previousSibling = (start) => {
    let parent = element(start).parent,
      siblings = Object.keys(state.source.elements).map(Number)
        .filter(other => other < start && element(other).parent === parent);
    return siblings.length ? Math.max(...siblings) : null;
  };

  /** Every note in the source, in page order. */
  const findNotes = () => {
    if (!state.source) { return []; }
    let doc = new DOMParser().parseFromString(state.source.html, 'text/html');
    return Array.from(doc.body.querySelectorAll(NOTE_SELECTOR))
      .filter(node => node.hasAttribute(SOURCE_ATTR))
      .map(node => {
        let start = Number(node.getAttribute(SOURCE_ATTR));
        return {
          start,
          line: element(start).line,
          text: node.textContent.replace(/\s+/g, ' ').trim(),
          author: node.getAttribute('data-author') || '',
          date: node.getAttribute('data-date') || '',
          tags: parseTags(node.getAttribute('data-tags')),
        };
      });
  };

  const noteHTML = (text, tags) => {
    let attributes = [
      'class="todo"',
      `data-author="${escapeHTML(author() || 'unknown')}"`,
      `data-date="${new Date().toISOString().replace(/\.\d+Z$/, 'Z')}"`,
    ];
    if (tags.length) { attributes.push(`data-tags="${escapeHTML(tags.join(' '))}"`); }
    return `<div ${attributes.join(' ')}>${escapeHTML(text.trim()).replace(/\n/g, '<br>\n')}</div>`;
  };

  /** A start tag with its data-tags attribute replaced (or removed). */
  const withTags = (startTag, tags) => {
    let cleaned = startTag.replace(/\s+data-tags\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)/i, ''),
      attribute = tags.length ? ` data-tags="${escapeHTML(tags.join(' '))}"` : '';
    return cleaned.replace(/\s*\/?>$/, close => attribute + close.trim());
  };

  // ---- saving --------------------------------------------------------

  /** Replaces source[start, end) with `replacement`, then shows the result. */
  const save = (edit) => api('POST', 'edit', {
    path: location.pathname,
    sha: state.source.sha,
    author: author(),
    ...edit,
  }).then(result => {
    toast(`Saved to ${result.entry.path}`);
    return refresh();
  });

  const addNote = (start, text, tags) => {
    let anchor = noteAnchor(start),
      at = element(anchor).end;
    return save({
      start: at, end: at, kind: 'note-add',
      replacement: `\n${indentAt(anchor)}${noteHTML(text, tags)}`,
      summary: truncate(text.trim(), 200),
    });
  };

  const resolveNote = (note) => {
    // Take the note's own line with it, if it has the line to itself.
    let text = state.source.text, from = note.start;
    while (from > 0 && ' \t'.includes(text[from - 1])) { from -= 1; }
    if (text[from - 1] === '\n') {
      from -= text[from - 2] === '\r' ? 2 : 1;
    } else {
      from = note.start;
    }
    return save({
      start: from, end: element(note.start).end, replacement: '', kind: 'note-resolve',
      summary: truncate(note.text, 200),
    });
  };

  // ---- rendering the page from annotated source ----------------------

  const refresh = (options) => {
    let keepScroll = !options || options.keepScroll !== false,
      scrollY = window.scrollY;
    // A topic page is drawn from a .topic file, not from its own HTML.
    if (llab.isTopicFile()) {
      state.source = null;
      state.log = [];
      renderPanel();
      return Promise.resolve();
    }
    let path = encodeURIComponent(location.pathname);
    return Promise.all([api('GET', `source?path=${path}`), api('GET', `log?path=${path}`)])
      .then(([source, log]) => {
        state.source = source;
        state.log = log.entries;
        state.rendering = true;
        try {
          llab.rebuildPageFromHTML(source.html, location.pathname + location.search, false);
        } finally {
          state.rendering = false;
        }
        if (keepScroll) { window.scrollTo({ top: scrollY, behavior: 'instant' }); }
        renderPanel();
      })
      .catch(error => {
        state.source = null;
        renderPanel(error.message);
      });
  };

  const liveElement = (start) => document.querySelector(`[${SOURCE_ATTR}="${start}"]`);

  const showOnPage = (start) => {
    let target = liveElement(start);
    if (!target) { return; }
    // Notes are hidden until "Toggle developer comments" shows them.
    if (target.matches(NOTE_SELECTOR) && target.offsetParent === null) { llab.toggleDevComments(); }
    target.scrollIntoView({ behavior: 'smooth', block: 'center' });
    target.classList.add('dev-edit-flash');
    setTimeout(() => target.classList.remove('dev-edit-flash'), 1600);
  };

  // ---- the editor dialog ---------------------------------------------

  const openEditor = (start, options) => {
    options = options || {};
    let info = element(start),
      original = sourceOf(start),
      isNote = !!liveNoteAt(start),
      status = h('p', { class: 'dev-edit-status', role: 'status' }),
      busy = (message) => { status.textContent = message; status.classList.remove('text-danger'); },
      fail = (error) => { status.textContent = error.message; status.classList.add('text-danger'); },
      run = (promise) => promise.then(() => ui.editor.close(), fail);

    let sourceBox = h('textarea', {
        class: 'form-control dev-edit-source', id: 'dev-edit-source', spellcheck: 'false',
        rows: Math.min(18, Math.max(4, original.split('\n').length + 1)),
      }),
      tagsBox = h('input', {
        class: 'form-control form-control-sm', id: 'dev-edit-tags', list: 'dev-edit-tag-list',
        placeholder: 'typo, content, …', autocomplete: 'off',
      });
    sourceBox.value = original;

    let saveEdit = () => {
      if (sourceBox.value === original) { return fail(new Error('Nothing changed.')); }
      busy('Saving…');
      run(save({
        start, end: info.end, replacement: sourceBox.value,
        kind: isNote ? 'note-edit' : 'edit',
        summary: `<${info.tag}> on line ${info.line}`,
      }));
    };

    let noteSection;
    if (isNote) {
      let note = liveNoteAt(start);
      tagsBox.value = note.tags.join(', ');
      noteSection = h('section', {},
        h('h3', {}, 'This is a note'),
        h('p', { class: 'dev-edit-meta' }, noteByline(note) || 'No author or date recorded.'),
        h('label', { class: 'form-label', for: 'dev-edit-tags' }, 'Tags'),
        h('div', { class: 'dev-edit-row' },
          tagsBox,
          h('button', {
            type: 'button', class: 'btn btn-sm btn-outline-primary',
            onclick: () => {
              let startTag = state.source.text.slice(start, info.tag_end),
                tagged = withTags(startTag, parseTags(tagsBox.value));
              if (tagged === startTag) { return fail(new Error('Nothing changed.')); }
              busy('Saving…');
              run(save({
                start, end: info.tag_end, replacement: tagged, kind: 'note-edit',
                summary: `tags: ${parseTags(tagsBox.value).join(', ') || '(none)'}`,
              }));
            },
          }, 'Save tags'),
          h('button', {
            type: 'button', class: 'btn btn-sm btn-outline-danger',
            onclick: () => { busy('Removing…'); run(resolveNote(note)); },
          }, 'Resolve (delete note)')));
    } else {
      let noteBox = h('textarea', {
        class: 'form-control', id: 'dev-edit-note', rows: 3,
        placeholder: 'What should change here?',
      });
      noteSection = h('section', {},
        h('h3', {}, 'Leave a note'),
        h('label', { class: 'visually-hidden', for: 'dev-edit-note' }, 'Note'),
        noteBox,
        h('div', { class: 'dev-edit-row' },
          h('label', { class: 'form-label', for: 'dev-edit-tags' }, 'Tags'),
          tagsBox,
          h('button', {
            type: 'button', class: 'btn btn-sm btn-primary',
            onclick: () => {
              if (!noteBox.value.trim()) { noteBox.focus(); return fail(new Error('Write a note first.')); }
              busy('Saving…');
              run(addNote(start, noteBox.value, parseTags(tagsBox.value)));
            },
          }, 'Add note')),
        h('p', { class: 'dev-edit-meta' },
          `Saved in the HTML as a todo box after this <${element(noteAnchor(start)).tag}>, ` +
          `signed ${author() || 'unknown'}.`));
    }

    let llmRow = null;
    if (state.status.llm) {
      let instruction = h('input', {
          class: 'form-control form-control-sm', id: 'dev-edit-instruction',
          placeholder: 'Tell Claude what to change…', 'aria-label': 'Instruction for Claude',
        }),
        ask = h('button', { type: 'button', class: 'btn btn-sm btn-outline-primary' }, 'Ask Claude');
      instruction.value = options.instruction || '';
      ask.addEventListener('click', () => {
        if (!instruction.value.trim()) { return instruction.focus(); }
        ask.disabled = true;
        busy('Asking Claude…');
        api('POST', 'llm', {
          path: location.pathname, source: sourceBox.value, instruction: instruction.value,
        }).then(result => {
          sourceBox.value = result.replacement;
          busy('Claude\'s proposal is in the box. Nothing is saved until you press "Save edit".');
        }, fail).then(() => { ask.disabled = false; });
      });
      llmRow = h('div', { class: 'dev-edit-row' }, instruction, ask);
    }

    ui.editor.replaceChildren(
      h('header', {},
        h('h2', {}, h('code', {}, `<${info.tag}>`), ` ${state.source.path}:${info.line}`),
        h('button', {
          type: 'button', class: 'btn btn-sm btn-outline-secondary',
          disabled: info.parent === null, title: 'Select the element that contains this one',
          onclick: () => openEditor(info.parent, options),
        }, '↑ Parent'),
        h('button', {
          type: 'button', class: 'btn-close', 'aria-label': 'Close',
          onclick: () => ui.editor.close(),
        })),
      noteSection,
      h('section', {},
        h('h3', {}, h('label', { for: 'dev-edit-source' }, 'Edit the HTML')),
        sourceBox,
        llmRow,
        h('div', { class: 'dev-edit-row' },
          h('button', { type: 'button', class: 'btn btn-sm btn-primary', onclick: saveEdit }, 'Save edit'),
          h('button', {
            type: 'button', class: 'btn btn-sm btn-outline-secondary',
            onclick: () => { sourceBox.value = original; busy(''); },
          }, 'Reset'))),
      status);
    if (!ui.editor.open) { ui.editor.showModal(); }
  };

  // ---- the panel -----------------------------------------------------

  let notes = [];
  const liveNoteAt = (start) => notes.find(note => note.start === start);

  const noteByline = (note) =>
    [note.author, note.date && formatDate(note.date)].filter(Boolean).join(' · ');

  /** The notes ticked in the panel, or all of them when none are ticked. */
  const chosenNotes = () => {
    let chosen = notes.filter(note => state.selected.has(note.start));
    return chosen.length ? chosen : notes;
  };

  const openIssue = () => {
    let chosen = chosenNotes(),
      github = state.status.github;
    if (!github.repository) {
      return toast('This checkout\'s "origin" remote is not a GitHub repository.', true);
    }
    let path = state.source.path,
      fileURL = `https://github.com/${github.repository}/blob/${github.branch || 'main'}/${path}`,
      title = `${document.title || path}: ` +
        (chosen.length === 1 ? truncate(chosen[0].text, 70) : `${chosen.length} notes`),
      lines = chosen.map(note => {
        let details = [`[line ${note.line}](${fileURL}#L${note.line})`, noteByline(note)]
          .filter(Boolean).join(', ');
        return `- [ ] ${note.text} (${details})` + note.tags.map(tag => ` \`${tag}\``).join('');
      }),
      body = [`**Page:** [\`${path}\`](${fileURL})`, `**Sent by:** ${author() || 'unknown'}`, '',
        ...lines].join('\n'),
      labels = Array.from(new Set(chosen.flatMap(note => note.tags)));
    let query = new URLSearchParams({ title, body: truncate(body, MAX_ISSUE_BODY) });
    if (labels.length) { query.set('labels', labels.join(',')); }
    window.open(`https://github.com/${github.repository}/issues/new?${query}`, '_blank', 'noopener');
  };

  const llmPrompt = () => {
    let path = state.source.path,
      sections = chosenNotes().map((note, index) => {
        let before = previousSibling(note.start),
          context = state.source.text.slice(before === null ? note.start : before,
            element(note.start).end),
          details = [`line ${note.line}`, note.tags.length && `tags: ${note.tags.join(', ')}`,
            noteByline(note)].filter(Boolean).join('; ');
        return [`## Note ${index + 1} (${details})`, '', note.text, '',
          'The note and the element just before it:', '', '```html',
          truncate(context, MAX_PROMPT_CONTEXT), '```'].join('\n');
      });
    return [
      `You are editing \`${path}\` in the bjc-r repository: the Beauty and Joy of Computing ` +
        'curriculum, a static site of hand-written HTML lab pages.',
      '',
      'Curriculum developers left the notes below on this page. Each one is a ' +
        '`<div class="todo">` (or `comment`) box in the HTML, placed right after the content ' +
        'it is about. Make the change each note asks for by editing the file, then delete that ' +
        'note\'s box. Keep the existing markup, class names and indentation, and change nothing ' +
        'the notes do not ask for. If a note is a question or is too vague to act on, leave it ' +
        'in place and say so.',
      '', ...sections].join('\n');
  };

  const showPrompt = () => {
    let box = h('textarea', { class: 'form-control dev-edit-source', rows: 16, readonly: true,
        'aria-label': 'Prompt' }),
      copied = h('span', { class: 'dev-edit-meta', role: 'status' });
    box.value = llmPrompt();
    ui.editor.replaceChildren(
      h('header', {},
        h('h2', {}, 'Prompt for an LLM'),
        h('button', { type: 'button', class: 'btn-close', 'aria-label': 'Close',
          onclick: () => ui.editor.close() })),
      h('p', { class: 'dev-edit-meta' },
        'Paste this into a coding agent (Claude Code, Copilot, …) running in this repository.'),
      box,
      h('div', { class: 'dev-edit-row' },
        h('button', {
          type: 'button', class: 'btn btn-sm btn-primary',
          onclick: () => {
            box.select();
            (navigator.clipboard ? navigator.clipboard.writeText(box.value)
              : Promise.reject(new Error('no clipboard')))
              .catch(() => document.execCommand('copy'))
              .then(() => { copied.textContent = 'Copied.'; });
          },
        }, 'Copy'),
        copied));
    ui.editor.showModal();
  };

  const noteItem = (note) => {
    let checkbox = h('input', {
      type: 'checkbox', class: 'form-check-input', checked: state.selected.has(note.start),
      'aria-label': `Select note: ${truncate(note.text, 60)}`,
      onchange: (event) => {
        state.selected[event.target.checked ? 'add' : 'delete'](note.start);
        renderActions();
      },
    });
    return h('li', {},
      checkbox,
      h('div', {},
        h('p', { class: 'dev-edit-note-text' }, truncate(note.text, 220) || '(empty note)'),
        h('p', { class: 'dev-edit-meta' },
          [`line ${note.line}`, noteByline(note)].filter(Boolean).join(' · '),
          note.tags.map(tag => h('span', { class: 'dev-edit-tag' }, tag))),
        h('div', { class: 'dev-edit-row' },
          h('button', { type: 'button', class: 'btn btn-sm btn-link',
            onclick: () => showOnPage(note.start) }, 'Show'),
          h('button', { type: 'button', class: 'btn btn-sm btn-link',
            onclick: () => openEditor(note.start) }, 'Edit'),
          state.status.llm && previousSibling(note.start) !== null ? h('button', {
            type: 'button', class: 'btn btn-sm btn-link',
            title: 'Ask Claude to apply this note to the element before it',
            onclick: () => openEditor(previousSibling(note.start), { instruction: note.text }),
          }, 'Ask Claude') : null,
          h('button', { type: 'button', class: 'btn btn-sm btn-link text-danger',
            onclick: () => resolveNote(note).catch(error => toast(error.message, true)) },
          'Resolve'))));
  };

  const renderActions = () => {
    let count = chosenNotes().length,
      which = state.selected.size ? `${count} selected` : `all ${count}`;
    ui.actions.replaceChildren(
      h('button', { type: 'button', class: 'btn btn-sm btn-outline-primary', disabled: !count,
        onclick: openIssue }, 'Open a GitHub issue'),
      h('button', { type: 'button', class: 'btn btn-sm btn-outline-primary', disabled: !count,
        onclick: showPrompt }, 'Copy as an LLM prompt'),
      h('p', { class: 'dev-edit-meta' }, count ? `Sends ${which} note${count === 1 ? '' : 's'}.` : ''));
  };

  const logItem = (entry) => h('li', {}, h('div', {},
    h('p', { class: 'dev-edit-note-text' },
      `${entry.kind}: ${truncate(entry.summary || `line ${entry.line}`, 120)}`),
    h('p', { class: 'dev-edit-meta' }, `${entry.author} · ${formatDate(entry.time)}`)));

  const renderPanel = (error) => {
    if (!state.active) { return; }
    notes = findNotes();
    state.selected = new Set(notes.map(note => note.start).filter(start => state.selected.has(start)));

    let nameBox = h('input', {
      class: 'form-control form-control-sm', id: 'dev-edit-author', autocomplete: 'name',
      onchange: (event) => localStorage.setItem(AUTHOR_KEY, event.target.value.trim()),
    });
    nameBox.value = author();
    ui.actions = h('div', { class: 'dev-edit-actions' });

    let body;
    if (error) {
      body = [h('p', { class: 'text-danger' }, error)];
    } else if (!state.source) {
      body = [h('p', {}, 'This page is built from a .topic file, so there is no HTML here to ' +
        'edit. Open one of its lab pages.')];
    } else {
      body = [
        h('p', { class: 'dev-edit-path' }, state.source.path),
        h('p', {}, 'Click anything on the page to leave a note about it or edit its HTML. ' +
          'Alt-click to use a link normally.'),
        h('h3', {}, `Notes on this page (${notes.length})`),
        notes.length ? h('ul', { class: 'dev-edit-list' }, notes.map(noteItem))
          : h('p', { class: 'dev-edit-meta' }, 'None yet.'),
        ui.actions,
        h('details', {},
          h('summary', {}, `Edit history (${state.log.length})`),
          state.log.length ? h('ul', { class: 'dev-edit-list' }, state.log.map(logItem))
            : h('p', { class: 'dev-edit-meta' }, 'No edits recorded for this page.'),
          h('p', { class: 'dev-edit-meta' }, `Kept in ${state.status.log}.`)),
      ];
      renderActions();
    }

    ui.panel.replaceChildren(
      h('header', {},
        h('h2', {}, 'Edit mode'),
        h('button', { type: 'button', class: 'btn-close', 'aria-label': 'Leave edit mode',
          onclick: deactivate })),
      h('label', { class: 'form-label', for: 'dev-edit-author' }, 'Your name, for notes and the edit log'),
      nameBox,
      ...body);
  };

  // ---- turning edit mode on and off ----------------------------------

  const activate = () => {
    state.active = true;
    sessionStorage.setItem(ACTIVE_KEY, '1');
    document.documentElement.classList.add('dev-edit-on');
    ui.panel.hidden = false;
    ui.launcher.hidden = true;
    renderPanel();
    return refresh();
  };

  const deactivate = () => {
    state.active = false;
    sessionStorage.removeItem(ACTIVE_KEY);
    document.documentElement.classList.remove('dev-edit-on');
    ui.panel.hidden = true;
    ui.launcher.hidden = false;
    setHover(null);
  };

  /** The source-mapped element a mouse event is about, or null. */
  const targetOf = (event) => {
    if (!state.active || !state.source || !(event.target instanceof Element)) { return null; }
    if (event.target.closest('.dev-edit-ui') || !event.target.closest(llab.selectors.FULL)) {
      return null;
    }
    let control = event.target.closest(INTERACTIVE);
    if (control && !control.hasAttribute(SOURCE_ATTR)) { return null; }
    let target = event.target.closest(`[${SOURCE_ATTR}]`);
    return target && element(target.getAttribute(SOURCE_ATTR)) ? target : null;
  };

  let hovered = null;
  const setHover = (target) => {
    if (hovered) { hovered.classList.remove('dev-edit-hover'); }
    hovered = target;
    if (hovered) { hovered.classList.add('dev-edit-hover'); }
  };

  const onClick = (event) => {
    if (event.altKey || event.metaKey || event.ctrlKey || event.button !== 0) { return; }
    let target = targetOf(event);
    if (!target) { return; }
    event.preventDefault();
    event.stopPropagation();
    openEditor(Number(target.getAttribute(SOURCE_ATTR)));
  };

  const buildUI = () => {
    ui.launcher = h('button', {
      type: 'button', class: 'dev-edit-ui dev-edit-launcher btn btn-sm btn-dark', onclick: activate,
    }, '✎ Edit page');
    ui.panel = h('aside', { class: 'dev-edit-ui dev-edit-panel', 'aria-label': 'Edit mode', hidden: true });
    ui.editor = h('dialog', { class: 'dev-edit-ui dev-edit-dialog', 'aria-label': 'Edit this element' });
    ui.toast = h('div', { class: 'dev-edit-ui dev-edit-toast', role: 'status', hidden: true });
    document.body.append(
      ui.launcher, ui.panel, ui.editor, ui.toast,
      h('datalist', { id: 'dev-edit-tag-list' }, SUGGESTED_TAGS.map(tag => h('option', { value: tag }))));

    // Capture, so this runs before the page's own link and button handlers.
    document.addEventListener('click', onClick, true);
    document.addEventListener('mouseover', (event) => setHover(targetOf(event)));
  };

  const init = () => {
    api('GET', 'status').then(status => {
      state.status = status;
      buildUI();

      // Moving to another page (next/previous) redraws it from plain HTML;
      // draw it again from annotated source so it stays editable.
      let rerenderPage = llab.rerenderPage;
      llab.rerenderPage = (...args) => {
        rerenderPage(...args);
        if (state.active && !state.rendering) { refresh({ keepScroll: false }); }
      };

      if (sessionStorage.getItem(ACTIVE_KEY)) { activate(); }
    }).catch(() => {
      // Not served by ./run-server (or started with --read-only): stay out
      // of the way.
    });
  };

  llab.devEdit = { state, activate, deactivate, refresh };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
