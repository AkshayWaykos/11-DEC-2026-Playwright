import time

from playwright.sync_api import Page

def test_getApptitle(page : Page):
    page.goto("https://www.facebook.com/")
    titleText= page.title()
    print("Get Title Text =",titleText)
    time.sleep(4)

