import time
from playwright.sync_api import Page

def test_getReferesh(page : Page):
    page.goto("https://www.facebook.com/")
    print("Page open")
    page.reload()
    print("Page Reloaded")
    time.sleep(4)