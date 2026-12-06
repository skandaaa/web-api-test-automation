
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProductsPage:

    product_names = (By.CLASS_NAME, "inventory_item_name")
    product_prices = (By.CLASS_NAME, "inventory_item_price")
    product_cards = (By.CLASS_NAME, "inventory_item")
    sort_dropdown = (By.CLASS_NAME, "product_sort_container")
    cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    product_detail_name = (By.CLASS_NAME, "inventory_details_name")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_product_names(self):
        self.wait.until(
            EC.presence_of_all_elements_located(self.product_names)
        )
        products = self.driver.find_elements(*self.product_names)
        return [product.text for product in products]

    def get_product_prices(self):
        self.wait.until(
            EC.presence_of_all_elements_located(self.product_prices)
        )
        products = self.driver.find_elements(*self.product_prices)
        return [product.text for product in products]

    def sort_products(self, option):
        dropdown = self.wait.until(
            EC.element_to_be_clickable(self.sort_dropdown)
        )
        Select(dropdown).select_by_value(option)

    def add_product_to_cart(self, product_name):

        self.wait.until(
            EC.presence_of_all_elements_located(self.product_cards)
        )

        product_card = (
            By.XPATH,
            f"//div[contains(@class,'inventory_item')][.//div[contains(@class,'inventory_item_name') and normalize-space()='{product_name}']]"
        )

        card = self.wait.until(
            EC.presence_of_element_located(product_card)
        )

        button = card.find_element(By.TAG_NAME, "button")

        self.wait.until(
            lambda driver: button.is_displayed() and button.is_enabled()
        )

        button.click()

    def open_product_details(self, product_name):

        self.wait.until(
            EC.presence_of_all_elements_located(self.product_cards)
        )

        product_card = (
            By.XPATH,
            f"//div[contains(@class,'inventory_item')][.//div[contains(@class,'inventory_item_name') and normalize-space()='{product_name}']]"
        )

        card = self.wait.until(
            EC.presence_of_element_located(product_card)
        )

        card.find_element(
            By.CLASS_NAME, "inventory_item_name"
        ).click()

        self.wait.until(
            EC.visibility_of_element_located(self.product_detail_name)
        )

    def open_cart(self):

        self.wait.until(
            EC.element_to_be_clickable(self.cart_icon)
        ).click()

        self.wait.until(
            EC.url_contains("cart.html")
        )
