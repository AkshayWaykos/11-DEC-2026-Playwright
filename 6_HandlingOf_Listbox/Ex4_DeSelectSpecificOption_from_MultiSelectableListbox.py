import time

from pip._internal.models import index
from playwright.sync_api import Page

def test_MultiSelectTable(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    ColorList=page.locator("select#colors")
    #select Options
    ColorList.select_option(index=[1,3,5])

    time.sleep(5)
    #De-Select Specific Option
    ColorList.select_option(index=[5])

    time.sleep(5)

