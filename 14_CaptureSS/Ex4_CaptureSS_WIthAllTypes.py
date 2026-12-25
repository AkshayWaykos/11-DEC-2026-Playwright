import time
from sys import path

from playwright.sync_api import Page

def test_CaptureSSWIthAllTypes(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
#full Page SS [full_page=]
    page.screenshot(path="C:\\Users\\Admin\\PycharmProjects\\PythonProject\\PythonProject\\11-DEC-2026-Playwright\\14_CaptureSS\\Screenshots\\Sample15.png",full_page=True)

#By Default visible SS [full_page=FALSE or no need to mention]
    page.screenshot(path="C:\\Users\\Admin\\PycharmProjects\\PythonProject\\PythonProject\\11-DEC-2026-Playwright\\14_CaptureSS\\Screenshots\\Sample16.png")

#Capture SS of specific Element.\
    page.locator("//a[text()='PlaywrightPractice']").click()
    time.sleep(2)
    logo=page.locator("//img[@alt='logo image']")
    logo.screenshot(path="C:\\Users\\Admin\\PycharmProjects\\PythonProject\\PythonProject\\11-DEC-2026-Playwright\\14_CaptureSS\\Screenshots\\Sample17.png")
    time.sleep(5)
    page.close()

