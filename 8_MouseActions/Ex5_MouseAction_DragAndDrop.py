import time

from playwright.sync_api import Page

def test1_MouseAction(page : Page):
    page.goto("https://demo.guru99.com/test/drag_drop.html")
    page.set_viewport_size({"width": 1111, "height": 1000})   #Maximize the screen
    page.wait_for_timeout(4000)
    time.sleep(5)
    source=page.locator("(//a[@class='button button-orange'])[2]")
    time.sleep(2)
    destination=page.locator("(//li[@class='placeholder'])[2]")
    time.sleep(2)
    source.drag_to(destination)
    time.sleep(5)