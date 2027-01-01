/*
 * <bjc-icon>: the prompts that recur all through the curriculum -- Talk with
 * Your Partner, Save your work, Pair Programming Swap, ...
 *
 *   <bjc-icon name="talk-with-your-partner"></bjc-icon>
 *   <bjc-icon name="talk-with-your-partner" mini></bjc-icon>
 *   <bjc-icon name="save" project="U1L3-Squiral"></bjc-icon>
 *   <bjc-icon name="save">Any other words.</bjc-icon>
 *
 * The ICONS section of /css/bjc.css draws all of it, so an icon that already
 * has its words needs nothing from this file. This file only saves typing:
 *   - an empty icon gets the usual words for its name, in the page's language
 *     (the 'icon.*' entries of llab.TRANSLATIONS, in library.js);
 *   - project="..." makes those words name the project to save;
 *   - a mini icon (the picture alone) gets its words as a tooltip. The words
 *     are hidden there, not removed, so screen readers still read them.
 *
 * Every icon is shown in /docs/icon_style_guide.html.
 */

// The usual words for an icon, as HTML. The translations may hold a little
// markup (<u> for the words to click, <span> around a project name), so the
// project name, which comes from the page, is escaped before it goes in.
llab.iconWords = (name, project) => {
  let key = `icon.${name}`;
  if (project && llab.TRANSLATIONS[`${key}.project`]) {
    let escaped = document.createElement('span');
    escaped.textContent = project;
    return llab.t(`${key}.project`, { project: escaped.innerHTML });
  }
  // llab.t answers with the key itself when it has no entry.
  return llab.TRANSLATIONS[key] ? llab.t(key) : '';
};

class BJCIcon extends HTMLElement {
  connectedCallback() {
    // While the page is still being read, a tag is connected before the text
    // inside it exists, so an empty icon cannot be told from a worded one yet.
    if (document.readyState === 'loading') {
      document.addEventListener('DOMContentLoaded', () => this.fillIn(), { once: true });
    } else {
      this.fillIn();
    }
  }

  fillIn() {
    if (!this.textContent.trim()) {
      this.innerHTML = llab.iconWords(this.getAttribute('name'), this.getAttribute('project'));
    }
    if (this.hasAttribute('mini') && !this.title) {
      this.title = this.textContent.trim();
    }
  }
}

customElements.define('bjc-icon', BJCIcon);
