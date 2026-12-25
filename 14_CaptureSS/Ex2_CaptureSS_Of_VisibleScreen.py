
import time
from playwright.sync_api import Page


def test_tc1(page:Page):

   page.goto("https://testautomationpractice.blogspot.com/")

   page.screenshot(path="C:\\Users\\Admin\\PycharmProjects\\PythonProject\\PythonProject\\11-DEC-2026-Playwright\\14_CaptureSS\\Screenshots\\Sample12.png", full_page=False)
   time.sleep(2)
   page.screenshot(path="C:\\Users\\Admin\\PycharmProjects\\PythonProject\\PythonProject\\11-DEC-2026-Playwright\\14_CaptureSS\\Screenshots\\Sample13.png") # by default , full_page=False
   time.sleep(2)
