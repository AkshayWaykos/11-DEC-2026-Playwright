import time

from playwright.sync_api import Page,expect


def test_radioBtn(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(2)

    maleBtn=page.locator("input#male")
    femailBrn=page.locator("input#female")

    expect(maleBtn).not_to_be_checked()
    expect(femailBrn).not_to_be_checked()

    expect(maleBtn).to_be_enabled()
    expect(femailBrn).to_be_enabled()

#Action Perform and checked.
    maleBtn.click()
    expect(maleBtn).to_be_checked()

    femailBrn.click()
    expect(femailBrn).to_be_checked()

#after not select femail ,male option deselect
    expect(maleBtn).not_to_be_checked()

    time.sleep(5)
