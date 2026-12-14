import time
from playwright.sync_api import Page

def test_allPageMethods(page : Page):
    #To open URL
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

    #To get URL in Text
    urlText=page.url
    print("Link Text = ",urlText)

    #To add wait
    page.wait_for_timeout(3000)

    #To get Title
    UrlTitle=page.title()
    print("Page Title =",UrlTitle)

    page.goto("https://www.facebook.com/")
    time.sleep(3)

    #To Move back and Forward
    page.go_back()
    time.sleep(4)
    page.go_forward()

    page.go_back()

    page.reload()

    time.sleep(4)

    #To click on STOP button
    page.click("text=START")

    time.sleep(5)
    #To click on check Box
    page.check("text=Accept terms")

    page.close()