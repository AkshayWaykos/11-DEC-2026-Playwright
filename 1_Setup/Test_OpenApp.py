import time

from playwright.sync_api import Page

def test_openBrowser(page : Page):
    page.goto("https://www.google.com")
    print("Google Application Open")
    time.sleep(5)


