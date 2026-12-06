import pytest
from playwright.sync_api import Page, expect
from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_add_backpack_to_cart(authorized_page: Page):
    inventory_page = InventoryPage(authorized_page)
    inventory_page.add_backpack_to_cart()
    expect(inventory_page.cart_badge).to_be_visible()
    expect(inventory_page.cart_badge).to_contain_text("1")
