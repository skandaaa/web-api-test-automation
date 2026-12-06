
import pytest
from pages.login_page import LoginPage

@pytest.mark.parametrize(
    "username, password, expected_url, expected_error",
    [
        ("standard_user", "secret_sauce",
         "https://www.saucedemo.com/inventory.html", None),

        ("wrong_user", "secret_sauce",
         "https://www.saucedemo.com/",
         "Username and password do not match"),

        ("standard_user", "wrong_password",
         "https://www.saucedemo.com/",
         "Username and password do not match"),

        ("", "secret_sauce",
         "https://www.saucedemo.com/",
         "Username is required"),

        ("standard_user", "",
         "https://www.saucedemo.com/",
         "Password is required")
    ]
)
def test_login(driver, username, password, expected_url, expected_error):

    login = LoginPage(driver)

    login.open()
    login.enter_username(username)
    login.enter_password(password)
    login.click_login()

    assert driver.current_url == expected_url

    if expected_error:
        assert expected_error in login.get_error_message()
