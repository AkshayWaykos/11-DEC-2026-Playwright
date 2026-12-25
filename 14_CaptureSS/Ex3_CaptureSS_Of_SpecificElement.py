
import time
from playwright.sync_api import Page


def test_tc1(page:Page):

   page.goto("https://testautomationpractice.blogspot.com/")

   STARTBtn=page.locator("//button[text()='START']")
   time.sleep(2)
   STARTBtn.screenshot(path="C:\\Users\\Admin\\PycharmProjects\\PythonProject\\PythonProject\\11-DEC-2026-Playwright\\14_CaptureSS\\Screenshots\\Sample14.png")
   time.sleep(2)
