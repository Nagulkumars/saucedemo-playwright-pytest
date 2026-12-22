import re
from playwright.sync_api import Page, expect

URL = "https://www.saucedemo.com/"

def test_valid_login(page: Page):
    page.goto(URL)
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

    expect(page).to_have_url(re.compile(".*inventory.html"))
    expect(page.locator(".title")).to_have_text("Products")

def test_invalid_password(page: Page):
    page.goto(URL)
    page.fill("#user-name", "standard_user")
    page.fill("#password", "wrong_password")
    page.click("#login-button")

    error = page.locator("[data-test='error']")
    expect(error).to_be_visible()
    expect(error).to_contain_text("Username and password do not match")

def test_empty_fields(page: Page):
    page.goto(URL)
    page.click("#login-button")

    error = page.locator("[data-test='error']")
    expect(error).to_be_visible()
    expect(error).to_contain_text("Username is required")