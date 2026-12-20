# frozen_string_literal: true

require_relative 'spec_helper'

RSpec.describe 'Curriculum list spacing', :js, type: :feature do
  before do
    visit '/bjc-r/sparks/student-pages/U4/L6/01-word2vec.html'
    find('main.full', wait: 15)
  end

  %w[ol ul].each do |tag|
    it "balances the spacing around a #{tag} within a paragraph" do
      gaps = page.evaluate_script(<<~JS)
        (() => {
          const fixture = document.createElement('div');
          document.querySelector('main.full').append(fixture);
          fixture.innerHTML = `<p><span>Introduction:</span>
            <#{tag}><li>First item</li><li>Second item</li></#{tag}>
            <span>Continuation.</span></p>`;
          const intro = fixture.querySelector('p span').getBoundingClientRect();
          const items = fixture.querySelectorAll('li');
          const first = items[0].getBoundingClientRect();
          const last = items[items.length - 1].getBoundingClientRect();
          const continuation = fixture.querySelector(':scope > span').getBoundingClientRect();
          const padding = parseFloat(getComputedStyle(items[0]).paddingTop);
          return [first.top + padding - intro.bottom, continuation.top - (last.bottom - padding)];
        })()
      JS
      expect(gaps[0]).to be_within(2).of(gaps[1])
    end
  end

  it 'retains ordinary paragraph spacing' do
    margin = page.evaluate_script(<<~JS)
      (() => {
        const fixture = document.createElement('div');
        fixture.innerHTML = '<p>First paragraph.</p><p>Second paragraph.</p>';
        document.querySelector('main.full').append(fixture);
        return parseFloat(getComputedStyle(fixture.firstElementChild).marginBottom);
      })()
    JS
    expect(margin).to be > 0
  end
end
