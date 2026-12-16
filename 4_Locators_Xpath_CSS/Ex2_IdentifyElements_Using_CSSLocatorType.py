import time

from playwright.sync_api import Page

def test_CSS(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(4)

    page.locator("input#name").fill("Akshay")
    page.wait_for_timeout(2000)

    page.locator("input#email").fill("akki@gmail.com")
    page.wait_for_timeout(2000)

    page.locator("input[placeholder='Enter Phone']").fill("9988334455")
    page.wait_for_timeout(2000)

    page.close()