import time

from playwright.sync_api import Page

def test_xpathLocator(page : Page):
    page.goto("https://www.saucedemo.com/")
    page.wait_for_timeout(2000)

    page.locator("//input[@id='user-name']").fill("standard_user")
    time.sleep(2)
    page.locator("//input[@id='password']").fill("secret_sauce")
    time.sleep(2)
    page.locator("//input[@id='login-button']").click()
    time.sleep(5)
    page.close()