
import time

from playwright.sync_api import Page,expect


def test_button(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(2)

    START=page.locator("//button[text()='START']")         #XPATH
    expect(START).to_be_visible()
    expect(START).to_be_enabled()
    expect(START).to_have_text("START")

    START.click()
    print("START clicked")

    STOP=page.locator("button.stop")                         #CSS
    expect(STOP).to_have_text("STOP")

    STOP.click()
    print("STOP clicked")

    time.sleep(5)
