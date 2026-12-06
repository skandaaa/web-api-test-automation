
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:

    first_name = (By.ID, "first-name")
    last_name = (By.ID, "last-name")
    postal_code = (By.ID, "postal-code")

    continue_button = (By.ID, "continue")
    finish_button = (By.ID, "finish")

    error_message = (By.CSS_SELECTOR, "[data-test='error']")
    confirmation_message = (By.CLASS_NAME, "complete-header")

    summary_items = (By.CLASS_NAME, "cart_item")

    def __init__(self, driver):
        self.driver = driver

    def enter_customer_details(self, first, last, postal):
        self.driver.find_element(*self.first_name).send_keys(first)
        self.driver.find_element(*self.last_name).send_keys(last)
        self.driver.find_element(*self.postal_code).send_keys(postal)

    def click_continue(self):
        self.driver.find_element(*self.continue_button).click()

    def get_error_message(self):
        return self.driver.find_element(*self.error_message).text

    def get_summary_items(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.summary_items)
        )
        return self.driver.find_elements(*self.summary_items)

    def finish_order(self):
        self.driver.find_element(*self.finish_button).click()

    def get_confirmation_message(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(
                self.confirmation_message
            )
        ).text
