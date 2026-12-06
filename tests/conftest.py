import pytest
from playwright.sync_api import Page


@pytest.fixture
def open_login_page(page: Page):
    # Подготовка (Setup): открываем страницу логина перед каждым тестом.
    page.goto("https://www.saucedemo.com/")
    # Передаём готовую страницу в сам тест
    return page
