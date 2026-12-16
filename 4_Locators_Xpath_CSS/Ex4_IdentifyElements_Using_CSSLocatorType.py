import time

from playwright.sync_api import Page

def test_CSSlocators(page : Page):
    page.goto("https://www.saucedemo.com/")
    page.wait_for_timeout(2000)
    page.locator("input#user-name").fill("performance_glitch_user")
    time.sleep(2)
    page.locator("input#password").fill("secret_sauce")
    time.sleep(2)
    page.locator("input#login-button").click()
    time.sleep(4)
