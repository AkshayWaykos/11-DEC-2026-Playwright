import time

from playwright.sync_api import Page

def test_scrollToElement(page: Page):

   # Open application
   page.goto("https://testautomationpractice.blogspot.com/")
   page.wait_for_timeout(5000)

   page.mouse.wheel(0,700)

   time.sleep(5)
   page.mouse.wheel(0,350)

   time.sleep(5)
   page.close()

