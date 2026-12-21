import time

from playwright.sync_api import Page


def test_switchToFrame(page:Page):
   page.goto("https://www.w3schools.com/js/tryit.asp?filename=tryjs_myfirst")

   framePage=page.locator("//iframe[@id='iframeResult']")

   framePage.locator("//button[contains(text(),'Click me to display Date and Time.')]")

   framePage.click()

   page.wait_for_timeout(5000)

