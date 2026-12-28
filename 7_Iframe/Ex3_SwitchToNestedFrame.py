import time

from playwright.sync_api import Page


def test_switchToFrame(page:Page):
   page.goto("https://codecaf.com/qa-playground/#nested-iframes")

   # Locate/switchTo outer frame
   outerFrame=page.frame_locator("iframe#outer-frame")

   # getText from outer frame
   outerText=outerFrame.locator("//p[text()='This is the outer frame (#outer-frame).']").inner_text()
   print("Outer Text Msg = ", outerText)

   # Locate/switchTo inner frame
   innerFrame=outerFrame.frame_locator("iframe#inner-frame")

   # gettext from nested frame
   innerText=innerFrame.locator("//p[text()='This is the innermost frame (#inner-frame).']").inner_text()
   print("Inner Text Msg = ", innerText)

   # Click button inside inner frame
   innerFrame.locator("//button[text()='Click me (nested-btn)']").click()

   time.sleep(5)

