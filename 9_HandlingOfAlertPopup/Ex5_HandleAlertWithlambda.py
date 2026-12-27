import time
from playwright.sync_api import Page

def test_HandleAlertWithLambda(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(2)

#Simple Alert -->Accept
    page.once("dialog" ,lambda dialog : dialog.accept())
    time.sleep(2)
    page.locator("//button[text()='Simple Alert']").click()
    page.wait_for_timeout(2000)
    print("Simple Alert --> Accept ")
    time.sleep(2)

#Confirmation Alert -->OK and Cancel
    page.once("dialog", lambda dialog: dialog.dismiss())
    time.sleep(2)
    page.locator("//button[text()='Confirmation Alert']").click()
    page.wait_for_timeout(2000)
    print("Confirmation Alert --> Dismiss ")
    time.sleep(2)

#Prompt Alert --->OK and cancel
    page.once("dialog", lambda dialog: dialog.accept("Akshay"))
    time.sleep(2)
    enterText=page.locator("//button[text()='Prompt Alert']").click()
    time.sleep(4)

#Get Msg from Page after Completed Prompt Alert.
    msg=page.locator("//p[@id='demo']").inner_text()
    print("After Completed Prompt Alert = ",msg)
    time.sleep(2)