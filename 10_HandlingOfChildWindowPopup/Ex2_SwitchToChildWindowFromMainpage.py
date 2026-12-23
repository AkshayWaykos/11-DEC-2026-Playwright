import time
from playwright.sync_api import Page, expect

def test_handle_alerts(page: Page):
   # Open application
   page.goto("https://skpatro.github.io/demo/links/")
   time.sleep(2)

   with page.expect_popup() as newWindowPop_up:
       page.locator("//input[@name='NewTab']").click()

   ChildWindow=newWindowPop_up.value
   ChildWindow.wait_for_load_state()

   time.sleep(2)

   ChildWindow.locator("(//span[contains(text(),'Training')])[1]").click()
   ChildWindow.wait_for_timeout(2000)

   page.close()





