import time

from playwright.sync_api import Page

def test_GetAppURl(page : Page):
    page.goto("https://www.facebook.com/")
    urlText=page.url
    print("Application URL = ",urlText)
    time.sleep(4)

