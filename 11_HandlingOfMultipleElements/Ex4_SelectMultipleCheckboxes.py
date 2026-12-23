import time
from playwright.sync_api import Page

def test_SelectMultipleCheckboxes(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    allCheckBox=page.locator("//table[@id='productTable']//input[@type='checkbox']")

    checkbox=allCheckBox.all()

    for eachCheckBox in checkbox:
        eachCheckBox.click()
        time.sleep(2)
        print("CheckBox Checked=")

    page.close()