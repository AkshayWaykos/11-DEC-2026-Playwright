import time

from playwright.sync_api import Page

def test_OpenBrowser(page : Page):
    page.goto("https://www.google.com/")
    print("Browser Open")
    time.sleep(8)

def test_getURL(page : Page):
    page.goto("https://www.facebook.com/")
    pageURL = page.url
    print("URL Of Page =", pageURL)
    time.sleep(4)

def test_getTitle(page : Page):
    page.goto("https://www.instagram.com/")
    pageTtiel=page.title()
    print("Page Title =", pageTtiel)
    time.sleep(4)

def test_pageReferesh(page : Page):
    page.goto("https://web.whatsapp.com/")
    page.reload()
    time.sleep(4)

    page.close()

