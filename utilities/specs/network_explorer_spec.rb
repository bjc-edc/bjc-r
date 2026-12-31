# frozen_string_literal: true

require_relative 'spec_helper'

# The network explorer (llab/script/network-graph.js) puts checkboxes of its own
# inside a question's prompt, so it has to keep working however the question
# around it is used.
RSpec.describe 'network explorer in a self-check question', :js, type: :feature do
  let(:question) { find('.MultipleChoice.Question', match: :first) }
  let(:explorer) { question.find('.network-explorer[data-network-graph-ready="true"]', wait: 15) }
  let(:status) { explorer.find('[role="status"]') }

  def press_space_on(node)
    explorer.find("input[value='#{node}']").send_keys(:space)
  end

  before { visit '/bjc-r/cur/programming/4-internet/1-reliable-communication/2-network-redundancy.html' }

  it 'switches nodes off from the keyboard and reports whether a path is left' do
    press_space_on(8)
    expect(status).to have_text('Switched off: 8. A message still gets through.')

    press_space_on(2)
    expect(status).to have_text('Switched off: 2, 8. No path is left')
  end

  it 'turns every node back on without moving focus' do
    press_space_on(8)
    reset = explorer.find('.network-explorer-reset')
    reset.send_keys(:enter)

    expect(status).to have_text('All 10 relay nodes are working.')
    expect(explorer).to have_no_css('input:checked')
    expect(page.evaluate_script('document.activeElement')).to eq(reset)
  end

  it 'keeps its checkboxes usable after Check Answer and Try Again' do
    question.find('.answer-choices-form input', match: :first).click
    question.find('.checkAnswerButton').click
    expect(question).to have_css('.option-feedback', visible: :visible, text: /\S/, wait: 5)
    expect(explorer).to have_no_css('input:disabled')

    question.find('.tryAgainButton').click
    expect(question).to have_css('.answer-choices-form input:enabled')
    press_space_on(8)
    expect(status).to have_text('Switched off: 8.')
  end
end
