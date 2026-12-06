
from playwright.sync_api import expect

BASE_URL = "https://www.saucedemo.com/"


def login(page):
    page.goto(BASE_URL)
    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")
    page.locator("#login-button").click()


def add_product_to_cart(page):
    page.locator(
        "[data-test='add-to-cart-sauce-labs-backpack']"
    ).click()
    page.locator(".shopping_cart_link").click()


def test_successful_checkout(page):
    login(page)
    add_product_to_cart(page)

    # Start checkout
    page.locator("#checkout").click()

    # Enter customer details
    page.locator("#first-name").fill("Skanda")
    page.locator("#last-name").fill("S")
    page.locator("#postal-code").fill("560001")

    page.locator("#continue").click()

    # Verify checkout overview
    expect(page.locator(".title")).to_have_text("Checkout: Overview")
    expect(page.locator(".cart_item")).to_have_count(1)

    # Finish checkout
    page.locator("#finish").click()

    # Verify order completion
    expect(page.locator(".complete-header")).to_have_text(
        "Thank you for your order!"
    )


def test_checkout_without_first_name(page):
    login(page)
    add_product_to_cart(page)

    page.locator("#checkout").click()

    # Leave first name empty
    page.locator("#last-name").fill("S")
    page.locator("#postal-code").fill("560001")
    page.locator("#continue").click()

    # Verify validation message
    expect(page.locator("[data-test='error']")).to_contain_text(
        "First Name is required"
    )


def test_checkout_without_postal_code(page):
    login(page)
    add_product_to_cart(page)

    page.locator("#checkout").click()

    page.locator("#first-name").fill("Skanda")
    page.locator("#last-name").fill("S")

    # Leave postal code empty
    page.locator("#continue").click()

    # Verify validation message
    expect(page.locator("[data-test='error']")).to_contain_text(
        "Postal Code is required"
    )
