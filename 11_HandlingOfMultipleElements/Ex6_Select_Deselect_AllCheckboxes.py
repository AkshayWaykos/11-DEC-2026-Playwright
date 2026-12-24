import time

from playwright.sync_api import Page

def test_Select_DeSelect_checkbox(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
#all Days Name get
    getDaysName=page.locator("//div[@class='form-group'][.//label[text()='Days:']]//label[@class='form-check-label']")

    DaysName=getDaysName.all_text_contents()
    print(DaysName)

#click all checkbox of weekDays
    allDaysCheckBoxs=page.locator("//div[@class='form-check form-check-inline']//input[@type='checkbox']")

    AllCheckBox=allDaysCheckBoxs.all()

    for eachCheckBox in AllCheckBox:
        eachCheckBox.check()
        time.sleep(1)

    print("Checked Done")

    for eachCheckBox in AllCheckBox:
        eachCheckBox.uncheck()
        time.sleep(1)
    print("Unchecked Done")

    time.sleep(5)


