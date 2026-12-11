"""Run against the local example. See README for the launch command."""

import sys

from playwright.sync_api import expect, sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch()
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8119")
    page.get_by_role("heading", level=1).first.wait_for(timeout=150_000)
    switch = page.get_by_role("switch", name="Enable reserve")
    gauge = page.get_by_role("progressbar", name="Available capacity")
    expect(gauge).to_have_attribute("aria-valuenow", "30")
    switch.focus()
    switch.press("Space")
    expect(switch).to_be_checked()
    expect(gauge).to_have_attribute("aria-valuenow", "80")
    page.locator("eva-button").get_by_role("button", name="Reset reserve").click()
    expect(switch).not_to_be_checked()
    expect(gauge).to_have_attribute("aria-valuenow", "30")

    host = page.locator("eva-switch").element_handle()
    original = switch.element_handle()
    host.evaluate("(el) => el.parentNode.append(el)")
    assert original.evaluate("(el) => el.isConnected")
    host.evaluate("(el) => el.remove()")
    assert original.evaluate("(el) => !el.getRootNode().host")
    host.evaluate("(el) => document.body.append(el)")
    expect(switch).to_be_visible()
    assert not errors, errors
    browser.close()
