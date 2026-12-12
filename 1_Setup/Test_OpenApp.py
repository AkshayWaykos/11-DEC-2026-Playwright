import time

from playwright.sync_api import Page

def test_openBrowser(page : Page):
    page.goto("https://www.google.com/")
    print("Browser Open")
    time.sleep(4)

#To Run the program with headed mood and with particulate browser.
# pytest -v -s 1_Setup/Test_OpenApp.py --headed --browser firefox

