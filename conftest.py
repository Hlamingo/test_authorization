import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="class")
def browser():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        context = browser.new_context()
        page = context.new_page()
        yield page
        context.close()
        browser.close()