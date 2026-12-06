
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

# Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

# Wait until Products page loads
wait = WebDriverWait(driver, 10)

wait.until(
    EC.presence_of_element_located(
        (By.CLASS_NAME, "product_sort_container")
    )
)

print("Current URL:", driver.current_url)
print("Page title:", driver.title)

# Locate dropdown
dropdown_element = driver.find_element(
    By.CLASS_NAME, "product_sort_container"
)

dropdown = Select(dropdown_element)

# Sort by price: low to high
dropdown.select_by_value("lohi")

# Print products
products = driver.find_elements(By.CLASS_NAME, "inventory_item")

for product in products:
    name = product.find_element(
        By.CLASS_NAME, "inventory_item_name"
    ).text

    price = product.find_element(
        By.CLASS_NAME, "inventory_item_price"
    ).text

    print(name, price)

driver.quit()
