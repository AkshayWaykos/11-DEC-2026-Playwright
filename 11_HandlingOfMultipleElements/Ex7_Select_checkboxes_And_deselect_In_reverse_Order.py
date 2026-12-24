import time
from playwright.sync_api import Page


def test_Select_DeSelect_checkbox_reverseOrder(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")

#click all checkbox of weekDays
    allDaysCheckBoxs=page.locator("//div[@class='form-check form-check-inline']//input[@type='checkbox']")

    AllCheckBox=allDaysCheckBoxs.all()

#Checked Checkboc
    for eachCheckBox in AllCheckBox:
        eachCheckBox.check()
        time.sleep(1)
    print("Checked in reverse Order")

#uncheck In reverse Order
    for eachCheckBox in reversed(AllCheckBox):
        eachCheckBox.uncheck()
        time.sleep(1)
    print("Unchecked in reverse order")