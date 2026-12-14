import time

from playwright.sync_api import Page,expect

def test_verify_pwLocators_get_by_title(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

    element=page.get_by_title("Home page link")

    expect(element).to_have_text("Home")

    time.sleep(4)