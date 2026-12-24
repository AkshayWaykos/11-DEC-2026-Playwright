import time

from playwright.sync_api import Page

def test_Select_DeSelect_checkbox(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    allCheckBox=page.locator("//div[@class='table-container']//input[@type='checkbox']")

    CheckBox=allCheckBox.all()

    # Select all checkboxes
    for eachCheckBox in CheckBox:
        eachCheckBox.click()
        time.sleep(1)

    # De-Select all checkboxes
    for eachCheckBox in CheckBox:
        eachCheckBox.uncheck()
        time.sleep(1)

    time.sleep(4)