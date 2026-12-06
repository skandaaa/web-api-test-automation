
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


def login_user(driver):

    login = LoginPage(driver)

    login.open()
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()


def add_backpack_to_cart(driver):

    products = ProductsPage(driver)

    products.add_product_to_cart("Sauce Labs Backpack")
    products.open_cart()


def test_verify_cart_products(driver):

    login_user(driver)

    add_backpack_to_cart(driver)

    cart = CartPage(driver)

    cart_products = cart.get_cart_products()

    assert "Sauce Labs Backpack" in cart_products


def test_remove_product_from_cart(driver):

    login_user(driver)

    add_backpack_to_cart(driver)

    cart = CartPage(driver)

    cart.remove_product("Sauce Labs Backpack")

    cart_products = cart.get_cart_products()

    assert "Sauce Labs Backpack" not in cart_products
    assert len(cart_products) == 0


def test_continue_shopping(driver):

    login_user(driver)

    add_backpack_to_cart(driver)

    cart = CartPage(driver)

    cart.continue_shopping()

    assert "inventory.html" in driver.current_url


def test_navigate_to_checkout(driver):

    login_user(driver)

    add_backpack_to_cart(driver)

    cart = CartPage(driver)

    cart.click_checkout()

    assert "checkout-step-one.html" in driver.current_url
