"""Browser tests. The same tests run on a PC, in GitHub and against the live site.

Local:  start the app, then   pytest tests
Live:   set BASE_URL to the site's address first
"""
import os
import re

import pytest
from playwright.sync_api import expect, sync_playwright

BASE_URL = os.environ.get("BASE_URL", "http://localhost:8080")
# The live app sleeps when idle, so the first visit can be slow.
TIMEOUT_MS = 60_000


@pytest.fixture()
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(BASE_URL, timeout=TIMEOUT_MS)
        yield page
        browser.close()


def colour(page):
    return page.locator("#message").evaluate("e => getComputedStyle(e).color")


def contrast_with_white(rgb):
    channels = [int(n) / 255 for n in re.findall(r"\d+", rgb)[:3]]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 1.05 / (0.2126 * r + 0.7152 * g + 0.0722 * b + 0.05)


def test_shows_message_and_button(page):
    expect(page.locator("#message")).to_have_text("Hello world")
    expect(page.get_by_role("button", name="Press me")).to_be_visible()


def test_every_press_changes_the_colour(page):
    button = page.get_by_role("button", name="Press me")
    seen = [colour(page)]
    for _ in range(50):
        button.click()
        now = colour(page)
        assert now != seen[-1], "the colour did not change"
        seen.append(now)
    assert len(set(seen)) > 10, "the colours do not look random"


def test_counts_the_presses(page):
    button = page.get_by_role("button", name="Press me")
    count = page.locator("#count")
    expect(count).to_have_text("Pressed 0 times")
    button.click()
    expect(count).to_have_text("Pressed 1 time")
    button.click()
    button.click()
    expect(count).to_have_text("Pressed 3 times")


def test_every_possible_colour_is_readable(page):
    colours = page.evaluate(
        """() => Array.from({length: 360}, (_, hue) => {
            const e = document.createElement('p');
            document.body.append(e);
            e.style.color = colourFor(hue);
            const c = getComputedStyle(e).color;
            e.remove();
            return c;
        })"""
    )
    assert min(contrast_with_white(c) for c in colours) >= 4.5


def test_health_check(page):
    reply = page.request.get(f"{BASE_URL}/health")
    assert reply.ok
    assert reply.text() == "ok"
