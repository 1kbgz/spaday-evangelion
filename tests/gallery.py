"""Exercise the Python gallery with a real browser."""

import json
import os
import sys
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

root = Path(__file__).resolve().parents[1]
expected = set(json.loads((root / "js/tools/registry-lock.json").read_text()))
expected -= {"ui", "sync-model", "chart-styles", "sync-styles"}
expected |= {"textarea", "at-field-monitor", "emergency-trigger", "checkbox-group"}

with sync_playwright() as playwright:
    browser = getattr(playwright, os.getenv("EVA_BROWSER", "chromium")).launch()
    page = browser.new_page(reduced_motion="reduce")
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.goto(sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8120/?theme=mono")
    page.get_by_role("heading", level=1).first.wait_for(timeout=150_000)
    selector = page.get_by_role("radiogroup", name="Theme", exact=True)
    expect(selector.get_by_role("radio", name="MONO", exact=True)).to_be_checked()
    sections = page.locator("main section")
    expect(sections).to_have_count(len(expected))
    assert set(sections.evaluate_all("(els) => els.map(el => el.id)")) == expected

    def section(slug):
        return page.locator(f"section#{slug}")

    tabs = section("tabs")
    tabs.get_by_role("tab", name="Reserve").click()
    expect(tabs.get_by_role("tabpanel", name="Reserve")).to_contain_text("Reserve circuit available.")
    shell = tabs.locator(".eu-shell")
    for theme, palette, accent, font in (
        ("original", "amber", "#f08724", "Barlow Condensed"),
        ("modern", "modern", "#d5b465", "Geist Variable"),
        ("mono", "mono", "#e9e9e9", "Geist Variable"),
    ):
        option = selector.get_by_role("radio", name=theme.upper(), exact=True)
        option.click()
        expect(option).to_be_checked()
        expect(page.locator(f'main section .eu-shell[data-theme="{palette}"]')).to_have_count(len(expected))
        section("emergency").get_by_text("Raise emergency").click()
        alarm = section("emergency").get_by_role("alertdialog")
        expect(alarm).to_be_visible()
        alarm.get_by_role("button").click()
        expect(alarm).not_to_be_visible()
        for slug in sorted(expected - {"emergency"}):
            preview = section(slug).locator(".eu-shell > :not(:empty), .eu-shell > svg, .eu-shell > textarea")
            expect(preview.first).to_be_visible()
        expect(shell).to_have_attribute("data-theme", palette)
        assert shell.evaluate("el => getComputedStyle(el).getPropertyValue('--eu-accent').trim()") == accent
        assert font in shell.evaluate("el => getComputedStyle(el).fontFamily")
        assert page.evaluate(
            """async font => (await document.fonts.load('500 14px "' + font + '"', 'Reserve')).length > 0""",
            font,
        )
        expect(tabs.get_by_role("tab", name="Reserve")).to_have_attribute("aria-selected", "true")

    topo = section("topo-map")
    expect(topo.locator("canvas").first).to_be_visible()
    top_view = topo.get_by_role("button", name="TOP", exact=True)
    top_view.click()
    expect(top_view).to_have_attribute("aria-pressed", "true")
    expect(topo.locator("eva-topo-map")).to_have_js_property("view", "top")

    group = section("checkbox-group")
    expect(group.get_by_role("checkbox", name="Primary")).to_be_checked()
    group.get_by_role("checkbox", name="Reserve").click()
    expect(group.locator("eva-checkbox-group")).to_have_js_property("value", ["primary", "reserve"])

    connector = section("connectors").get_by_role("button", name="R-0302 seated", exact=True)
    expect(connector).to_have_css("position", "absolute")
    connector.click()
    expect(section("connectors").get_by_role("button", name="R-0302 severed")).to_have_attribute("aria-pressed", "false")
    expect(section("waveform").locator("canvas")).to_be_visible()
    expect(section("at-field-monitor").locator("canvas")).to_be_visible()

    dialog = section("dialog")
    trigger = dialog.get_by_role("button", name="View settings")
    trigger.click()
    expect(dialog.get_by_role("dialog", name="Station settings")).to_be_visible()
    dialog.get_by_role("button", name="Close").click()
    expect(dialog.get_by_role("dialog")).not_to_be_visible()
    expect(trigger).to_be_focused()

    select = section("select")
    select.get_by_role("combobox").click()
    select.get_by_role("option", name="Reserve").click()
    expect(select.get_by_role("combobox")).to_have_text("Reserve")
    field = section("input").get_by_role("textbox")
    field.fill("Operator B")
    expect(page.locator("eva-input")).to_have_js_property("value", "Operator B")
    section("button").get_by_role("button").click()
    expect(section("button").locator("output")).to_have_text("Check complete")

    flow = section("flow")
    expect(flow.get_by_role("heading", name="Logic Flow", exact=True)).to_be_visible()
    expect(flow.locator(".react-flow__node")).to_have_count(2)
    expect(flow.locator(".react-flow__edge")).to_have_count(1)
    diagram = flow.locator(".react-flow")
    diagram.evaluate("el => el.scrollIntoView({block: 'center'})")
    bounds = diagram.bounding_box()
    viewport = diagram.locator(".react-flow__viewport")
    initial_transform = viewport.evaluate("el => el.style.transform")
    page.mouse.move(bounds["x"] + 70, bounds["y"] + 20)
    page.mouse.down()
    page.mouse.move(bounds["x"] + 100, bounds["y"] - 60, steps=12)
    page.mouse.up()
    assert viewport.evaluate("el => el.style.transform") != initial_transform
    assert page.evaluate("getSelection().isCollapsed")
    node = diagram.locator(".react-flow__node").first
    name = node.locator(".eu-flow-name")
    name.scroll_into_view_if_needed()
    label = name.bounding_box()
    initial_position = node.evaluate("el => el.style.transform")
    page.mouse.move(label["x"] + 12, label["y"] + 8)
    page.mouse.down()
    page.mouse.move(label["x"] + 68, label["y"] + 35, steps=10)
    page.mouse.up()
    assert node.evaluate("el => el.style.transform") != initial_position
    assert page.evaluate("getSelection().isCollapsed")
    heading = flow.get_by_role("heading", name="Logic Flow")
    heading.scroll_into_view_if_needed()
    title = heading.bounding_box()
    page.mouse.move(title["x"] + 1, title["y"] + title["height"] / 2)
    page.mouse.down()
    page.mouse.move(title["x"] + 120, title["y"] + title["height"] / 2, steps=8)
    page.mouse.up()
    assert "Logic Flow" in page.evaluate("getSelection().toString()")
    for slug in ("area-chart", "line-chart", "bar-chart"):
        expect(section(slug).locator("svg").first).to_be_visible()
    flash = page.locator("eva-alert-flash")
    expect(flash.locator(".eu-af")).to_have_css("position", "absolute")
    flash.evaluate("(el) => { el.addEventListener('eva-done', () => el.open = false, {once:true}); el.options = {contained:false}; }")
    expect(flash.locator(".eu-af")).to_have_css("position", "fixed")
    page.keyboard.press("Escape")
    expect(flash.locator(".eu-af")).to_have_count(0)
    assert not errors, errors
    browser.close()
    print(f"{len(expected)} wrappers and gallery interactions passed")
