import pytest
from playwright.sync_api import Page, expect
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


@pytest.mark.smoke
def test_add_backpack_to_cart(authorized_page: Page):
    inventory_page = InventoryPage(authorized_page)
    inventory_page.add_backpack_to_cart()
    expect(inventory_page.cart_badge).to_be_visible()
    expect(inventory_page.cart_badge).to_contain_text("1")


@pytest.mark.smoke
def test_e2e_purchase_flow(authorized_page: Page):
    inventory_page = InventoryPage(authorized_page)
    checkout_page = CheckoutPage(authorized_page)
    inventory_page.add_backpack_to_cart()
    inventory_page.open_cart()
    checkout_page.start_checkout()
    checkout_page.fill_shipping_info("Roman", "Molokov", "101000")
    checkout_page.finish_order()
    expect(checkout_page.complete_header).to_contain_text("Thank you for your order!")
