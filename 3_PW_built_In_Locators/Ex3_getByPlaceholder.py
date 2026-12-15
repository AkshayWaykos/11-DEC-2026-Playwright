import time

from playwright.sync_api import Page

def test_getPlaceholderVal(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    page.wait_for_timeout(3000)

#Enter Name with placeholder locators and sent value through fill.
    page.get_by_placeholder("Enter your full name").fill("AKSHAY")

    page.wait_for_timeout(3000)

    page.get_by_placeholder("Phone number (xxx-xxx-xxxx)").fill("9988776655")

    page.wait_for_timeout(3000)

    page.get_by_placeholder("Type your message here...").fill("Okkkkkkkkkkkkkk")

    page.wait_for_timeout(3000)

    page.get_by_placeholder("Search products...").fill("India")

    page.wait_for_timeout(3000)

    page.click("text=Search")

    time.sleep(5)