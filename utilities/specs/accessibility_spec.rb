# frozen_string_literal: true

# Run accessibility specs for all pages in the website.
# This runs the axe accessibility checker on each page in a headless browser.

# spec_helper ensures the website is built and can be served locally
require_relative 'bjc_helper'
require_relative 'spec_helper'

# ===== Page / Course List
# Use course as a tag (`rspec --tag bjc4nyc`) to run only the tests for that course.
COURSES = %w[
  bjc4nyc
  bjc4nyc.es
  sparks
  bjc4nyc_teacher
  sparks-teacher
].freeze
ALL_PAGES = BJCSpecs.complete_bjc_grouped_file_list(COURSES)
# ===============================

# ====== AXE Configuration
# Axe-core test standards groups
# See https://github.com/dequelabs/axe-core/blob/develop/doc/API.md#axe-core-tags
REQUIRED_A11Y_STANDARDS = %i[wcag2a wcag2aa].freeze
# These are currently labelled as "optional" until the basic tests are passing.
COMPLETE_A11Y_STANDARDS = %i[wcag21a wcag21aa wcag22aa wcag2a-obsolete best-practice section508].freeze

# axe-core rules that are not required to be accessible / do not apply
# See: https://github.com/dequelabs/axe-core/blob/develop/doc/rule-descriptions.md
# This should be empty and all additions should be extensively documented, or temporary.
SKIPPED_RULES = [].freeze

# These are elements that are not required to be accessible
EXCLUDED_ELEMENTS = [
  # should be used very sparingly.
  '[data-a11y-errors="true"]',
  # Developer Tools, which aren't visible in production
  '.todo',
  '.comment',
  '.commentBig',
  '.ap-standard',
  '.csta-standard',
  # 3rd-party YouTube embeds — false positives from YouTube's own iframe markup.
  '[aria-label="YouTube Video Player"]',
  '#movie_player',
  # 3rd-party embedded content (YouTube players, gapminder.org charts,
  # etc.) is excluded one iframe at a time by tagging the offending
  # element with data-a11y-errors="true" in the source page (covered
  # by the top-level selector above). Tagging per iframe — rather than
  # blanket-excluding all iframes — keeps it visible in source review
  # which 3rd-party embeds we're knowingly opting out of, and lets us
  # still axe-test any first-party iframes we add later.
  # TODO: items below here **must** be fixed eventually.
  'var' # Snap! elements don't have enough color contrast.
].freeze

# ====== Checks axe does not make
# Problems Siteimprove reports on the live site that no axe rule covers.
# Returns [{ rule:, help:, nodes: [outerHTML snippets] }].
SITEIMPROVE_CHECKS_JS = <<~'JS'
  (function(excluded) {
    const skip = el => excluded.some(sel => el.closest(sel));
    const all = sel => [...document.querySelectorAll(sel)].filter(el => !skip(el));
    const snippet = el => el.outerHTML.replace(/\s+/g, ' ').slice(0, 200);
    const checks = [];
    const check = (rule, help, nodes) => {
      if (nodes.length) { checks.push({ rule, help, nodes: nodes.map(snippet) }); }
    };

    check('decorative-image-with-title',
      'An image with alt="" is decorative and must not also have a title. ' +
      'Describe the image in alt, or remove the title.',
      all('img[alt=""][title]'));

    check('image-placeholder-src',
      'The image src is empty or names a directory, not a file.',
      all('img').filter(img => /^$|\/$/.test(img.getAttribute('src') || '')));

    check('list-without-items',
      'A <ul> or <ol> has content but no <li> children.',
      all('ul, ol').filter(list => list.children.length > 0 &&
        ![...list.children].some(c => c.tagName === 'LI')));

    const seen = new Map();
    all('[id]').forEach(el => seen.set(el.id, (seen.get(el.id) || []).concat(el)));
    check('duplicate-id',
      'More than one element has this id, so a <label for> or aria reference ' +
      'can reach only the first.',
      [...seen.values()].filter(els => els.length > 1).map(els => els[1]));

    // Siteimprove SIA-R79. llab.wrapPreformattedCode() normally does this.
    const inCode = node => node.parentElement.closest('code, samp, kbd');
    check('pre-without-code',
      'The text of a <pre> must be inside <code>, <samp> or <kbd>, or the ' +
      '<pre> must be in a <figure>.',
      all('pre').filter(pre => {
        if (pre.closest('figure')) { return false; }
        const walker = document.createTreeWalker(pre, NodeFilter.SHOW_TEXT);
        while (walker.nextNode()) {
          if (walker.currentNode.textContent.trim() && !inCode(walker.currentNode)) { return true; }
        }
        return false;
      }));

    return checks;
  })(arguments[0]);
JS

# Shaped like an axe failure so spec_summary.rb counts these too.
def siteimprove_failure_message(failures)
  cases = failures.each_with_index.map do |failure, index|
    nodes = failure['nodes'].map { |node| "      #{node}" }.join("\n")
    "  #{index + 1}) #{failure['rule']}: #{failure['help']}\n#{nodes}"
  end
  "Found #{failures.length} problems that Siteimprove reports and axe does not:\n\n#{cases.join("\n\n")}"
end

def test_tags(tags)
  # Adds "course_wcag22" tag to the list.
  tags << tags.join('_')
  tags.to_h { |k| [k.to_sym, true] }
end

# Create a readable path for specs from the page URL
def trimmed_url(url)
  path = url.gsub('/bjc-r', '')
  path.split('?').first # Trim all query parameters for readability.
end

def topic_from_url(url)
  return '-' unless url =~ /topic=(.*)\.topic/

  "- #{Regexp.last_match(1)}"
end

def a11y_test_cases(course, url)
  # A little hacky, but `rspec --tag` doesn't allow "and" conditions.
  # Allows CI to run only the tests for a specific course AND standard.
  wcag20_tags = test_tags([course, :wcag20])
  wcag22_tags = test_tags([course, :wcag22])
  siteimprove_tags = test_tags([course, :siteimprove])

  describe "#{course} #{topic_from_url(url)} (#{trimmed_url(url)}) :", :js, type: :feature do
    before do
      visit(url)

      # binding.irb
      skip("TODO: #{url} is a 404 page.") if page.html.include?('File not found:')

      # Expand all optional content (ifTime/takeItFurther <details>, Bootstrap
      # collapse hints) so axe tests what's inside — axe skips hidden content.
      # This must run directly: `visit` returns after the load event, so
      # assigning window.onload here would never fire.
      expand_all_js = <<~JS
        document.querySelectorAll('details').forEach(el => el.open = true);
        // Show Bootstrap 5 collapse targets (.collapse.show { display: block })
        // without waiting on the transition. aria-expanded is also flipped on
        // any linked toggle so axe reads the same open state a user would.
        document.querySelectorAll('.collapse').forEach(el => {
          el.classList.add('show');
          if (el.id) {
            document.querySelectorAll(
              `[data-bs-toggle="collapse"][href="#${el.id}"], ` +
              `[data-bs-toggle="collapse"][data-bs-target="#${el.id}"]`
            ).forEach(t => t.setAttribute('aria-expanded', 'true'));
          }
        });
      JS
      page.execute_script(expand_all_js)
      # llab converts .ifTime/.takeItFurther boxes to <details> and inserts
      # [w3-include-html] fragments asynchronously; re-expand until nothing
      # is left closed (bounded, so a page with no disclosures adds no time).
      5.times do
        break if page.evaluate_script(
          'document.querySelectorAll("details:not([open]), .collapse:not(.show)").length === 0'
        )

        sleep 0.1
        page.execute_script(expand_all_js)
      end
    end

    # These tests should always be enabled.
    it 'is WCAG 2.0 accessible', **wcag20_tags do
      expect(page).to be_axe_clean
        .according_to(*REQUIRED_A11Y_STANDARDS)
        .skipping(*SKIPPED_RULES)
        .excluding(*EXCLUDED_ELEMENTS)
    end

    it 'is WCAG 2.2 accessible', **wcag22_tags do
      expect(page).to be_axe_clean
        .according_to(*COMPLETE_A11Y_STANDARDS)
        .skipping(*SKIPPED_RULES)
        .excluding(*EXCLUDED_ELEMENTS)
    end

    it 'passes the Siteimprove checks axe does not cover', **siteimprove_tags do
      failures = page.evaluate_script(SITEIMPROVE_CHECKS_JS.strip.chomp(';'), EXCLUDED_ELEMENTS)
      expect(failures).to be_empty, -> { siteimprove_failure_message(failures) }
    end

    #  Run tests only on a subset of rules when necessary.
    # it 'passes a subset a11y rules', **subset_tags do
    #   expect(page).to be_axe_clean
    #     .checking_only(%i|
    #       color-contrast
    #     |)
    #     .excluding(*excluded_elements)
    # end

    # TODO: This test *kind of* works, but has too many false positives.
    # Some URLs fail on GitHub actions which are actually valid when used by a human.
    # it 'has no broken links', **subset_tags do
    #   passed_test = true
    #   page.all('a').each do |link|
    #     url = link['href']
    #     next unless url

    #     # All google docs seem to report 401's falsely in CI.
    #     next if url.match(/docs\.google\.com/)

    #     response = Net::HTTP.get_response(URI(url))
    #     unless [200, 301, 302, 303].include?(response.code.to_i)
    #       passed_test = false
    #       puts "Broken link: #{url} returned a #{response.code}"
    #     end
    #   end
    #   expect(passed_test).to be true
    # end
  end
end

ALL_PAGES.each do |course, pages|
  pages.each { |url| a11y_test_cases(course, url) }
end
