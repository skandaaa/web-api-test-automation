
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    cart_items = (By.CLASS_NAME, "cart_item")
    cart_product_names = (By.CLASS_NAME, "inventory_item_name")
    cart_list = (By.CLASS_NAME, "cart_list")

    checkout_button = (By.ID, "checkout")
    continue_shopping_button = (By.ID, "continue-shopping")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_cart_products(self):

        self.wait.until(
            EC.visibility_of_element_located(self.cart_list)
        )

        products = self.driver.find_elements(
            *self.cart_product_names
        )

        return [product.text for product in products]

    def remove_product(self, product_name):

        product_locator = (
            By.XPATH,
            f"//div[contains(@class,'cart_item')][.//div[contains(@class,'inventory_item_name') and normalize-space()='{product_name}']]"
        )

        item = self.wait.until(
            EC.presence_of_element_located(product_locator)
        )

        remove_button = item.find_element(
            By.CSS_SELECTOR,
            "button[data-test^='remove']"
        )

        remove_button.click()

        self.wait.until(
            EC.invisibility_of_element_located(product_locator)
        )

    def click_checkout(self):

        button = self.wait.until(
            EC.element_to_be_clickable(self.checkout_button)
        )

        button.click()

        self.wait.until(
            EC.url_contains("checkout-step-one.html")
        )

    def continue_shopping(self):

        button = self.wait.until(
            EC.element_to_be_clickable(self.continue_shopping_button)
        )

        button.click()

        self.wait.until(
            EC.url_contains("inventory.html")
        )
