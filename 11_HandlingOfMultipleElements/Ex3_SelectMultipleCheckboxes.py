import time

from playwright.sync_api import Page

def test_SelectMultipleCheckBox(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    allCheckBox=page.locator("//div[@class='form-check form-check-inline']//input[@type='checkbox']")

    allcheckBoxObj=allCheckBox.all()

    for eachCheckBox in allcheckBoxObj:
        eachCheckBox.click()
        time.sleep(2)
        print("CheckBox Checked")

    page.close()
