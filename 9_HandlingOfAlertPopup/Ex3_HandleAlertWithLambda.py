import time
from tkinter import dialog

from playwright.sync_api import Page

def test_handle_alerts(page: Page):
   # Open application
   page.goto("https://demo.guru99.com/test/delete_customer.php")
   page.wait_for_timeout(2000)

   page.locator("//input[@type='text']").fill("6543")

   page.once("dialog" , lambda dialog :print("Alert MSg=",dialog.message))

   page.once("dialog" , lambda dialod : dialod.dismiss())

   page.once("dialog",lambda dialog : dialog.accept())

   page.locator("//input[@type='submit']").click()
   time.sleep(5)

   page.close()