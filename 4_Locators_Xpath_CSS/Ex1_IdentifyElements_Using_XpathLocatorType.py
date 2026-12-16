import time

from playwright.async_api import Page

def test_xpath(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(5)
    #Enter Name
    page.locator("//input[@id='name']").fill("Akshay")
    page.wait_for_timeout(2000)

    #Enter Email
    page.locator("//input[@id='email']").fill("akki@gmail.com")
    page.wait_for_timeout(2000)

    #Enter Phone no
    page.locator("//input[@id='phone']").fill("9922883377")
    page.wait_for_timeout(2000)

    page.close()
