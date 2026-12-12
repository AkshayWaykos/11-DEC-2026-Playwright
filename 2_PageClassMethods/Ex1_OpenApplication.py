import time

from playwright.sync_api import Page

def test_OpenApplication(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    print("Application Open")
    time.sleep(4)
