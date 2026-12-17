import time

from playwright.sync_api import Page,expect


def test_button(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(2)

    Start_Stop_Button=page.locator("//button[text()='START' or text()='STOP']")
    expect(Start_Stop_Button).to_have_text("START")
    Start_Stop_Button.click()

    expect(Start_Stop_Button).to_have_text("STOP")
    Start_Stop_Button.click()

    expect(Start_Stop_Button).to_have_text("START")
    time.sleep(5)


