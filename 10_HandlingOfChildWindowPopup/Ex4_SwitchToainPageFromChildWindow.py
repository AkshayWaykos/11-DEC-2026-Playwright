import time
from playwright.sync_api import Page

def test_handle_multiple_windows(page: Page):
   # Open main page
   page.goto("https://skpatro.github.io/demo/links/")
   time.sleep(2)
#New Tab
   with page.expect_popup() as NewTab:
       page.locator("//input[@name='NewTab']").click()

   ChildWindow=NewTab.value
   ChildWindow.wait_for_load_state()

   time.sleep(2)

   ChildWindow.locator("(//span[text()='WebdriverIO'])[1]").click()
   ChildWindow.wait_for_timeout(2000)

#New Window
   with page.expect_popup() as NewWindow:
       page.locator("//input[@name='NewWindow']").click()

   MainWindow=NewWindow.value
   MainWindow.wait_for_load_state()

   time.sleep(5)
   MainWindow.wait_for_timeout(2000)

   ChildWindow.close()
   MainWindow.close()





