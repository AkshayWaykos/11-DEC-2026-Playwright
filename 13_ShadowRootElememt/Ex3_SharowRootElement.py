import time

from playwright.sync_api import Page

def test_ShadowRootEle(page : Page):

    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(2)

    page.locator("#shadow_host").locator("//input[type='text']").fill("AKSHAY")
    time.sleep(2)

    page.locator("#shadow_host").locator("//input[type='checkbox']").click()
    time.sleep(2)

