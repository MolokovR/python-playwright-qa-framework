import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage


@pytest.fixture
def authorized_page(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    return page


@pytest.fixture
def open_login_page(page: Page):
    # Подготовка (Setup): открываем страницу логина перед каждым тестом.
    page.goto("https://www.saucedemo.com/")
    # Передаём готовую страницу в сам тест
    return page
