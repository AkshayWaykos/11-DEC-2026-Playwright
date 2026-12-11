import time

from playwright.sync_api import Page

def test_openBrowser(page : Page):
    page.goto("https://www.google.com/")
    textTitile=page.title()
    print("=================")
    print(textTitile)
    print("Beowser Open")
    time.sleep(4)