import time

from playwright.sync_api import Page

def test_TakeSS_witAllType(page : Page):
    page.goto("https://automationstepbystep.com/")
    time.sleep(2)

    #Full Page SS
    page.screenshot(path="C:\\Users\\Admin\\PycharmProjects\\PythonProject\\PythonProject\\11-DEC-2026-Playwright\\14_CaptureSS\\29Dec2026_1.png",full_page=True)
    time.sleep(3)

    #Visible Screen SS
    page.screenshot(path="C:\\Users\\Admin\\PycharmProjects\\PythonProject\\PythonProject\\11-DEC-2026-Playwright\\14_CaptureSS\\29Dec2026_2.png")
    time.sleep(3)

    #Specific element SS
    pageLogo=page.locator("a#logo")
    pageLogo.screenshot(path="C:\\Users\\Admin\\PycharmProjects\\PythonProject\\PythonProject\\11-DEC-2026-Playwright\\14_CaptureSS\\29Dec2026_3.png")
    time.sleep(3)
