
import time
from playwright.sync_api import Page


def test_tc1(page:Page):

   page.goto("https://www.youtube.com/")

   page.screenshot(path="C:\\Users\\Admin\\PycharmProjects\\PythonProject\\PythonProject\\11-DEC-2026-Playwright\\14_CaptureSS\\Screenshots\\Sample11.png", full_page=True)

   time.sleep(2)