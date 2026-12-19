import time

from playwright.sync_api import Page

def test_MultiSelectTable(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    multiSelectListBox=page.locator("select#colors")

#Select Option
    multiSelectListBox.select_option(index=[1,3,4])


    time.sleep(10)
#De-Select Option
    multiSelectListBox.select_option([])
    page.wait_for_timeout(8000)
