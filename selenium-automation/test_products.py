
from selenium import webdriver
from selenium.webdriver.common.by import By

# Launch browser
driver = webdriver.Chrome()

# Open SauceDemo
driver.get("https://www.saucedemo.com/")

# Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

# Find all product names
products = driver.find_elements(By.CLASS_NAME, "inventory_item_name")

# Print product names
for product in products:
    print(product.text)

# Print total products
print("Total products:", len(products))

# Close browser
driver.quit()
