# frozen_string_literal: true

# Chrome 158 rejects the "*" origin that Capybara 3.40.0 passes to
# `Storage.clearDataForOrigin` at the end of ChromeDriver#reset!, so every
# browser spec errors in teardown with "invalid argument: * is not a valid URL".
#
# Upstream issue: https://github.com/teamcapybara/capybara/issues/2865
# Upstream fix:   https://github.com/teamcapybara/capybara/pull/2868 (merged, not yet released)
#
# This applies the same fix: when Chrome rejects "*", clear every cookie, then
# clear local storage for the origin of the page being reset. It only applies
# to 3.40.0; delete this file once a Capybara release includes #2868.
module CapybaraChrome158Reset
  def reset!
    # reset! navigates to about:blank before clearing storage, so remember
    # the origin of the page being reset first.
    @origin_before_reset = http_origin_of_current_page if @browser
    super
  ensure
    @origin_before_reset = nil
  end

  private

  def execute_cdp(cmd, params = {})
    super
  rescue Selenium::WebDriver::Error::InvalidArgumentError
    raise unless cmd == 'Storage.clearDataForOrigin' && params[:origin] == '*'

    super('Network.clearBrowserCookies')
    return unless @origin_before_reset && clear_all_storage?

    super(cmd, { origin: @origin_before_reset, storageTypes: 'local_storage' })
  end

  def http_origin_of_current_page
    origin = Addressable::URI.parse(current_url)&.origin
    origin if origin&.start_with?('http')
  rescue StandardError
    nil
  end
end

if Capybara::VERSION == '3.40.0'
  Capybara::Selenium::Driver::ChromeDriver.prepend(CapybaraChrome158Reset)
else
  warn "#{__FILE__}: Capybara is #{Capybara::VERSION}, not 3.40.0. " \
       'If it includes teamcapybara/capybara#2868, delete this patch.'
end
