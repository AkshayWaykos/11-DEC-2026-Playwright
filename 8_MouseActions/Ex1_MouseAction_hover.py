import time

from playwright.sync_api import Page,expect

def test_mouseHover(page:Page):

   # Open Flipkart application
   page.goto("https://www.flipkart.com/")
   page.wait_for_timeout(5000)

   # Click on close button
   page.locator("//span[@class='b3wTlE']").click()
   page.wait_for_timeout(3000)

   # 1: Identify mouse over element
   LOGIN=page.locator("//a[@title='Login']")

   LOGIN.hover()

   # Click on Orders link
   page.locator("(//span[text()='More'])[1]").click()

   time.sleep(5)