import time

from playwright.sync_api import Page

def test_TakeSSOfApplication(page : Page):
    page.goto("https://demo.guru99.com/test/simple_context_menu.html")

    page.screenshot(path="C:\\Users\\Admin\\PycharmProjects\\PythonProject\\PythonProject\\11-DEC-2026-Playwright\\14_CaptureSS\\Simple21.png",full_page=True)
    time.sleep(4)
    CaptureSS=page.locator("//img[@src='/logo.png']")
    CaptureSS.screenshot(path="C:\\Users\\Admin\\PycharmProjects\\PythonProject\\PythonProject\\11-DEC-2026-Playwright\\14_CaptureSS\\Simple22.png")
    time.sleep(4)
