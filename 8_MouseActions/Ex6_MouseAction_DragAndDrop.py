import time

from playwright.sync_api import Page

def test1_MouseAction(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(4000)

    point1=page.locator("(//span[@class='ui-slider-handle ui-corner-all ui-state-default'])[1]")
    time.sleep(5)
    point2=page.locator("//span[@style='left: 60%;']")
    time.sleep(5)