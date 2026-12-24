import time

from playwright.sync_api import Page

def test_SelectCheckBoxExcept5(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    CheckBox=page.locator("//table[@id='productTable']//input[@type='checkbox']")
    CheckBoxListObject=CheckBox.all()

#Expect 2 all check box will checked
    checkBoxCount =1
    for eachCheckBox in CheckBoxListObject:
        if checkBoxCount !=2:
            eachCheckBox.check()
            time.sleep(1)
        checkBoxCount+=1

    time.sleep(2)
#Only 2nd number check Box.
    for eachCheckBox in reversed(CheckBoxListObject):
        if eachCheckBox.is_checked():
            eachCheckBox.uncheck()
            time.sleep(1)

    CheckBoxListObject[1].check()
    time.sleep(3)
    page.close()