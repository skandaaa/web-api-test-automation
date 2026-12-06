
from selenium.webdriver.common.by import By

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage


def login_user(driver):
    login = LoginPage(driver)

    login.open()
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()


def test_product_listing(driver):
    login_user(driver)

    products = ProductsPage(driver)

    product_names = products.get_product_names()

    assert len(product_names) == 6
    assert "Sauce Labs Backpack" in product_names


def test_product_sorting(driver):
    login_user(driver)

    products = ProductsPage(driver)

    products.sort_products("lohi")

    prices = products.get_product_prices()

    numeric_prices = [
        float(price.replace("$", "")) for price in prices
    ]

    assert numeric_prices == sorted(numeric_prices)


def test_product_details(driver):
    login_user(driver)

    products = ProductsPage(driver)

    products.open_product_details("Sauce Labs Backpack")

    product_name = driver.find_element(
        By.CLASS_NAME, "inventory_details_name"
    ).text

    assert product_name == "Sauce Labs Backpack"


def test_add_product_to_cart(driver):
    login_user(driver)

    products = ProductsPage(driver)

    products.add_product_to_cart("Sauce Labs Backpack")
    products.open_cart()

    cart = CartPage(driver)

    cart_products = cart.get_cart_products()

    assert "Sauce Labs Backpack" in cart_products
