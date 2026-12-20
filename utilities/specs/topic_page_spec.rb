# frozen_string_literal: true

# How llab turns a .topic file into a topic page (llab/script/topic.js).
# The fixture is the documented example, so the docs and the tests agree.
#
# Run with: bundle exec rspec utilities/specs --tag topic_page

require_relative 'spec_helper'

EXAMPLE_TOPIC = '/bjc-r/topic/topic.html?topic=../llab/docs/example.topic'

RSpec.describe 'Topic page rendering', :js, :topic_page, type: :feature do
  # The text of each direct child of a section's list, without nested blocks.
  def list_items(section)
    section.all(:xpath, './ol/li').map { |li| li.first('a', minimum: 0)&.text || li.text }
  end

  def section_titled(title)
    find('.topic section', text: title, match: :first)
  end

  def open_topic(url = EXAMPLE_TOPIC)
    visit(url)
    find('.topic section', match: :first, wait: 15)
  end

  before { open_topic }

  it 'renders one section per heading, in file order' do
    headings = all('.topic section > h2').map(&:text)
    expect(headings).to eq(['Big Ideas', 'Activities', 'First: lets do this',
                            'Second section', 'Third section is the very very best!'])
  end

  it 'only ever puts list items directly inside a list' do
    stray = page.evaluate_script(<<~JS)
      [...document.querySelectorAll('.topic ol, .topic ul')]
        .flatMap(list => [...list.children])
        .filter(child => child.tagName !== 'LI')
        .map(child => child.outerHTML.slice(0, 80))
    JS
    expect(stray).to be_empty
    expect(page).to have_no_css('.topic ol:empty')
  end

  describe 'info blocks' do
    it 'groups adjacent lines into one box above the section list' do
      section = section_titled('Big Ideas')
      expect(section.all('.big-idea').length).to eq(1)
      expect(section.all('.big-idea li').map(&:text)).to eq(
        ['Get comfortable with the Snap! user interface.', 'Get experience debugging using single-step.']
      )
      expect(section).to have_xpath('./h2/following-sibling::*[1][self::div][@class="big-idea"]')
    end

    it 'leaves the resource after a box as a linked list item' do
      expect(list_items(section_titled('Big Ideas'))).to eq(['This is a Video', 'This is a Reading'])
      expect(section_titled('Big Ideas')).to have_link('This is a Video')
    end

    it 'makes a block between sections when written after resources' do
      block = find(:xpath, '//section[h2[starts-with(., "First")]]/following-sibling::section[1]')
      expect(block).to have_no_css('h2')
      expect(block).to have_no_css('ol > li > a')
      expect(block.all('.big-idea li').map(&:text)).to eq(['The sections below are optional.'])
      expect(section_titled('First: lets do this')).to have_no_css('.big-idea')
    end
  end

  describe 'resources' do
    it 'lists them in order, linked when a link is given' do
      section = section_titled('First: lets do this')
      expect(list_items(section)).to eq(
        ['This is a Resource', 'A resource with no link', 'This is a Quiz', 'This is an External Resource']
      )
      expect(section).to have_no_link('A resource with no link')
    end

    it 'opens a link to another site inside the site frame' do
      link = section_titled('First: lets do this').find_link('This is an External Resource')
      expect(link[:href]).to include('/llab/html/empty-curriculum-page.html')
      expect(link[:href]).to include('src=https%3A%2F%2Fsnap.berkeley.edu%2F')
    end
  end

  describe 'text and raw HTML' do
    it 'puts a line with no keyword above the list when it comes first' do
      section = section_titled('Second section')
      expect(section).to have_xpath('./p[.="This paragraph introduces the second section."]/following-sibling::ol')
    end

    it 'puts a line with no keyword inside the list item it follows' do
      item = section_titled('Second section').find(:xpath, './ol/li[1]')
      expect(item).to have_link('A resource with a note')
      expect(item).to have_css('p', text: 'This note belongs to the resource above it.')
    end

    it 'puts a section image above the list, not in it' do
      ['First: lets do this', 'Second section'].each do |title|
        section = section_titled(title)
        expect(section).to have_xpath('./img[contains(@class, "imageRight")]/following-sibling::ol')
        expect(section).to have_no_css('ol img')
      end
    end

    it 'places raw HTML the same way' do
      section = section_titled('Third section')
      expect(section).to have_xpath('./p[@class="example-intro"]/following-sibling::ol')
      expect(section.find(:xpath, './ol/li[1]')).to have_css('ul.example-details > li', count: 2)
      expect(list_items(section).length).to eq(2)
    end
  end

  describe 'with ?novideo' do
    before { open_topic("#{EXAMPLE_TOPIC}&novideo") }

    it 'hides every video line' do
      expect(list_items(section_titled('Big Ideas'))).to eq(['This is a Reading'])
    end
  end

  describe 'the parsed model' do
    it 'gives an info block after resources a section of its own' do
      sections = page.evaluate_script(<<~JS)
        fetch('/bjc-r/llab/docs/example.topic').then(r => r.text()).then(text =>
          llab.parseTopicFile(text).topics[0].contents.map(s =>
            [s.title, s.contents.map(c => c.type || 'text').join(' ')]))
      JS
      expect(sections).to eq(
        [
          ['Big Ideas', 'big-idea big-idea video reading'],
          ['Activities', 'learning-goal learning-goal'],
          ['First: lets do this', 'raw-html resource resource quiz extresource'],
          ['', 'big-idea'],
          ['Second section', 'text raw-html resource text'],
          ['Third section <b>is the very very best!</b>', 'raw-html resource raw-html resource']
        ]
      )
    end
  end
end
