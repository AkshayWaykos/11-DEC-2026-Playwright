import time

from playwright.sync_api import Page,expect


def test_CheckBox(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(2)

    sundayCheckBox=page.locator("input#sunday")
    expect(sundayCheckBox).to_be_visible()
    expect(sundayCheckBox).to_be_enabled()

    expect(sundayCheckBox).not_to_be_checked()

    sundayCheckBox.check()

    expect(sundayCheckBox).to_be_checked()
