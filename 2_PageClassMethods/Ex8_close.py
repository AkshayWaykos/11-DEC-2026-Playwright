import time

from playwright.sync_api import Page

def test_closed(page : Page):
    page.goto("https://www.google.com/")
    time.sleep(4)
    page.goto("https://www.facebook.com/")
    time.sleep(4)
    page.go_back()
    time.sleep(4)
    page.go_forward()
    time.sleep(4)
    page.close()