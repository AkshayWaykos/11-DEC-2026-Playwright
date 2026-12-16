import time
from playwright.sync_api import Page,expect


def test_Locator7_get_by_Role(page:Page):
   page.goto("https://testautomationpractice.blogspot.com/")
   time.sleep(5)

   headingOfPage=page.get_by_role("heading",name= "Automation Testing Practice")
   expect(headingOfPage).to_be_visible()

   time.sleep(5)