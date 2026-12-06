
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def open_checkout(driver):

    login = LoginPage(driver)

    login.open()
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    WebDriverWait(driver, 10).until(
        EC.url_contains("inventory.html")
    )

    products = ProductsPage(driver)

    products.add_product_to_cart("Sauce Labs Backpack")
    products.open_cart()

    cart = CartPage(driver)

    cart_products = cart.get_cart_products()

    assert "Sauce Labs Backpack" in cart_products

    cart.click_checkout()


def test_checkout_with_valid_details(driver):

    open_checkout(driver)

    checkout = CheckoutPage(driver)

    checkout.enter_customer_details(
        "Skanda", "S", "560001"
    )

    checkout.click_continue()

    assert "checkout-step-two.html" in driver.current_url

    items = checkout.get_summary_items()

    assert len(items) == 1

    checkout.finish_order()

    message = checkout.get_confirmation_message()

    assert message == "Thank you for your order!"


def test_checkout_without_first_name(driver):

    open_checkout(driver)

    checkout = CheckoutPage(driver)

    checkout.enter_customer_details(
        "", "S", "560001"
    )

    checkout.click_continue()

    assert "Error: First Name is required" in checkout.get_error_message()


def test_checkout_without_last_name(driver):

    open_checkout(driver)

    checkout = CheckoutPage(driver)

    checkout.enter_customer_details(
        "Skanda", "", "560001"
    )

    checkout.click_continue()

    assert "Error: Last Name is required" in checkout.get_error_message()


def test_checkout_without_postal_code(driver):

    open_checkout(driver)

    checkout = CheckoutPage(driver)

    checkout.enter_customer_details(
        "Skanda", "S", ""
    )

    checkout.click_continue()

    assert "Error: Postal Code is required" in checkout.get_error_message()
