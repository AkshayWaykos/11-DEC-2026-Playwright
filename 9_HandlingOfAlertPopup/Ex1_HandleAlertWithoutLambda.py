import time

from playwright.sync_api import Page

#without lambda function
def getPop_upText(dialog):
    print("Pop-up Text=",dialog.message)

def ClickOkButtonFromAlertPop_up(dialog):
    dialog.accept()

def ClickOnCancleButtonfromAlertPop_up(dialog):
    dialog.dissmis()

def test_HandleAlert(page: Page):
    page.goto("https://demo.guru99.com/test/delete_customer.php")
    time.sleep(4)
    page.locator("//input[@type='text']").fill("4321")

    page.once("dialog" ,getPop_upText)

    page.once("dialog" ,ClickOkButtonFromAlertPop_up)

    #page.once("dialog" ,ClickOnCancleButtonfromAlertPop_up)

    page.locator("//input[@type='submit']").click()
    page.close()