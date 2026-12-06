
import pytest
from playwright.sync_api import expect


BASE_URL = "https://www.saucedemo.com/"


def test_valid_login(page):

    page.goto(BASE_URL)

    page.locator("#user-name").fill("standard_user")
    page.locator("#password").fill("secret_sauce")

    page.locator("#login-button").click()

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    expect(page.locator(".title")).to_have_text("Products")


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        ("wrong_user", "secret_sauce",
         "Username and password do not match"),

        ("standard_user", "wrong_password",
         "Username and password do not match"),

        ("", "secret_sauce",
         "Username is required"),

        ("standard_user", "",
         "Password is required")
    ]
)
def test_invalid_login(page, username, password, expected_error):

    page.goto(BASE_URL)

    page.locator("#user-name").fill(username)
    page.locator("#password").fill(password)

    page.locator("#login-button").click()

    error = page.locator("[data-test='error']")

    expect(error).to_contain_text(expected_error)

    expect(page).to_have_url(BASE_URL)
