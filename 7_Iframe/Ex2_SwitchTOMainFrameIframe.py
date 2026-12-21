import time

from playwright.sync_api import Page


def test_switchToFrame(page:Page):
   page.goto("https://www.w3schools.com/js/tryit.asp?filename=tryjs_myfirst")

   framePage=page.locator("//iframe[@id='iframeResult']")

   framePage.locator("//button[contains(text(),'Click me to display Date and Time.')]")
   time.sleep(4)
   framePage.click()
   time.sleep(4)
   page.locator("a#menuButton").click()

   time.sleep(5)