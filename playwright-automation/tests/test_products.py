
from playwright.sync_api import expect

BASE_URL = "https://www.saucedemo.com/"


def login(page):
    page.goto(BASE_URL)
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()
    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )


def test_verify_product_listing(page):
    login(page)

    products = page.locator(".inventory_item")

    # Verify that 6 products are displayed
    expect(products).to_have_count(6)

    # Verify product names are visible
    expect(page.locator(".inventory_item_name").first).to_be_visible()


def test_sort_products_low_to_high(page):
    login(page)

    # Select Price (low to high)
    page.locator(".product_sort_container").select_option("lohi")

    # Verify the first product after sorting
    first_product = page.locator(".inventory_item_name").first
    first_price = page.locator(".inventory_item_price").first

    expect(first_product).to_have_text("Sauce Labs Onesie")
    expect(first_price).to_have_text("$7.99")
