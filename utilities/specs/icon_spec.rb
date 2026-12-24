# frozen_string_literal: true

# Drives <bjc-icon>, the picture-and-words prompts (Talk with Your Partner,
# Save your work, ...) on real curriculum pages.
#
#   bundle exec rspec utilities/specs/icon_spec.rb
#
# An icon is drawn by css/bjc.css, but its words are filled in by
# llab/script/icon.js from llab.TRANSLATIONS, and its picture is one of the
# SVGs in img/icons/. Nothing ties those three lists together but a spec that
# looks at the page a student gets.

require_relative 'spec_helper'

UNIT_1_PAGES = '/bjc-r/cur/programming/1-introduction'
GOSSIP = "#{UNIT_1_PAGES}/2-gossip-and-greet/2-gossip.html".freeze
GOSSIP_ES = "#{UNIT_1_PAGES}/2-gossip-and-greet/2-gossip.es.html".freeze
FOR_BLOCK = "#{UNIT_1_PAGES}/3-drawing/6-the-for-block.html".freeze
FOR_BLOCK_ES = "#{UNIT_1_PAGES}/3-drawing/6-the-for-block.es.html".freeze
TIC_TAC_TOE = '/bjc-r/cur/programming/3-lists/1-abstraction/5-building-tic-tac-toe.html'
ICON_STYLE_GUIDE = '/bjc-r/docs/icon_style_guide.html'

# The words are added once the page's scripts have run, so every lookup waits.
ICON_WAIT = { wait: 10 }.freeze

# For each icon on the page: its name, its words, and the picture the
# stylesheet draws for it ("none" when the name is not one it knows).
ICON_PICTURES_JS = <<~JS
  Array.from(document.querySelectorAll('bjc-icon')).map(function (icon) {
    var drawnOn = icon.hasAttribute('mini') ? icon : [icon, '::before'];
    return {
      name: icon.getAttribute('name'),
      words: icon.textContent.trim(),
      picture: getComputedStyle.apply(null, [].concat(drawnOn)).backgroundImage
    };
  })
JS

RSpec.describe 'icons', :js, type: :feature do
  describe 'an empty icon' do
    it 'shows the usual words for its name' do
      visit(GOSSIP)
      expect(page).to have_css('bjc-icon[name="talk-with-your-partner"]', text: 'Talk with Your Partner', **ICON_WAIT)
    end

    it 'shows them in Spanish on a Spanish page' do
      visit(GOSSIP_ES)
      expect(page).to have_css('bjc-icon[name="talk-with-your-partner"]', text: 'Habla con tu compañero', **ICON_WAIT)
    end
  end

  describe 'an icon with a project' do
    it 'names the project to save' do
      visit(FOR_BLOCK)
      expect(page).to have_css('bjc-icon[project="U1L3-Squiral"]',
                               exact_text: 'Save this as "U1L3-Squiral"', **ICON_WAIT)
    end

    it 'keeps the name and its quotation marks in one piece' do
      visit(FOR_BLOCK_ES)
      expect(page).to have_css('bjc-icon[project="U1L3-Cuadriral"]',
                               exact_text: 'Guárdalo como "U1L3-Cuadriral"', **ICON_WAIT)
      expect(page).to have_css('bjc-icon > span', exact_text: '"U1L3-Cuadriral"')
    end
  end

  it 'leaves words typed between the tags alone' do
    visit(TIC_TAC_TOE)
    expect(page).to have_css('bjc-icon[name="save"]', exact_text: 'Save. You will use this later.', **ICON_WAIT)
  end

  describe 'an icon that is a link' do
    before { visit(GOSSIP) }

    it 'has all of its words in the link' do
      expect(page).to have_css('a.run > bjc-icon[name="load"]',
                               exact_text: 'Click here to load a starter project. Then save it.', **ICON_WAIT)
    end

    it 'underlines only the words to click' do
      expect(page).to have_css('a.run > bjc-icon[name="load"] u', exact_text: 'Click here', **ICON_WAIT)
      decoration = find('a.run > bjc-icon[name="load"]').evaluate_script('getComputedStyle(this).textDecorationLine')
      expect(decoration).to eq('none')
    end
  end

  describe 'a mini icon' do
    before do
      visit(GOSSIP)
      # The tooltip is the last thing icon.js sets.
      find('bjc-icon[mini][title]', match: :first, **ICON_WAIT)
    end

    it 'keeps its words for screen readers and shows them as a tooltip' do
      mini = find('bjc-icon[mini]', match: :first)
      expect(mini[:title]).to eq('Talk with Your Partner')
      expect(mini.text(:all)).to eq('Talk with Your Partner')
    end

    it 'is a circle no wider than the picture needs' do
      size = find('bjc-icon[mini]', match: :first).evaluate_script('[this.offsetWidth, this.offsetHeight]')
      expect(size[0]).to eq(size[1])
      expect(size[0]).to be < 60
    end
  end

  # The Icon Style Guide shows every icon, so it is where a name that is
  # missing from the stylesheet, the translations or img/icons/ would show up.
  describe 'the Icon Style Guide' do
    before do
      visit(ICON_STYLE_GUIDE)
      find('bjc-icon[mini][title]', match: :first, **ICON_WAIT)
    end

    it 'has words and a picture for every icon' do
      icons = page.evaluate_script(ICON_PICTURES_JS)
      expect(icons.length).to be > 40

      expect(icons.select { |icon| icon['words'].empty? }.map { |icon| icon['name'] }).to be_empty
      expect(icons.reject { |icon| icon['picture'].include?('/img/icons/') }.map { |icon| icon['name'] }).to be_empty
    end

    it 'points every picture at a file that exists' do
      pictures = page.evaluate_script(ICON_PICTURES_JS)
                     .map { |icon| icon['picture'][%r{/bjc-r/img/icons/[\w-]+\.svg}] }.uniq
      missing = pictures.reject { |path| File.exist?(File.join(FILE_SERVER_ROOT, path)) }
      expect(missing).to be_empty
    end
  end
end
