import re
from playwright.sync_api import Page, expect, sync_playwright

def test_example_homepage_has_get_started_link(page: Page):
    page.goto("https://playwright.dev/")

    # Expect a title "to contain" a substring.
    expect(page).to_have_title(re.compile("Playwright"))

    # Click the get started link.
    page.get_by_role("link", name="Get started").click()

    # Expects page to have a heading with the name of Installation.
    expect(page.get_by_role("heading", name="Installation")).to_be_visible()

def test_example_documentation_link(page: Page):
    page.goto("https://playwright.dev/")

    # Click the "Docs" link
    page.get_by_role("link", name="Docs").click()

    # Expect to be on the docs introduction page
    expect(page).to_have_url(re.compile(".*docs/intro"))

    # Verify that the "Installation" heading is visible
    expect(page.get_by_role("heading", name="Installation")).to_be_visible()