import pytest
from playwright.sync_api import Page
from axe_playwright_python.sync_playwright import Axe


@pytest.mark.a11y
@pytest.mark.xfail(
    reason="Known WCAG issues on saucedemo: missing h1 and landmark regions (Bug #A11Y-01)"
)
def test_login_page_accessibility(open_login_page: Page):
    axe = Axe()
    results = axe.run(open_login_page)
    assert results.violations_count == 0, results.generate_report()
