import time
from playwright.sync_api import Page

def test_Select_expect3_checkbox(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

#click all checkbox of weekDays
    allDaysCheckBoxs=page.locator("//div[@class='form-check form-check-inline']//input[@type='checkbox']")

    AllCheckBox=allDaysCheckBoxs.all()

    i = 1
    for eachCheckBox in AllCheckBox:
        if i !=3:
            eachCheckBox.check()
            time.sleep(2)
        i+=1
    time.sleep(2)


