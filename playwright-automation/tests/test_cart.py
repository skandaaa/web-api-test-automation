
from playwright.sync_api import expect

BASE_URL = "https://www.saucedemo.com/"


def login(page):
    page.goto(BASE_URL)
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()


def test_add_product_to_cart(page):
    login(page)

    # Add backpack to cart
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()

    # Verify cart badge
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")

    # Open cart
    page.locator(".shopping_cart_link").click()

    # Verify backpack is present in cart
    cart_product = page.locator(".cart_item .inventory_item_name")
    expect(cart_product).to_have_count(1)
    expect(cart_product).to_have_text("Sauce Labs Backpack")


def test_remove_product_from_cart(page):
    login(page)

    # Add product
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()

    # Open cart
    page.locator(".shopping_cart_link").click()

    # Remove product
    page.locator("[data-test='remove-sauce-labs-backpack']").click()

    # Verify cart is empty
    expect(page.locator(".cart_item")).to_have_count(0)
    expect(page.locator(".shopping_cart_badge")).to_have_count(0)
