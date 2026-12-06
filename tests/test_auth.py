import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


@pytest.mark.smoke
def test_successful_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.get_by_text("Products")).to_be_visible()


@pytest.mark.regression
def test_locked_out_user_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("locked_out_user", "secret_sauce")

    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text(
        "Sorry, this user has been locked out"
    )


@pytest.mark.regression
def test_empty_username_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("", "")

    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_contain_text("Username is required")
