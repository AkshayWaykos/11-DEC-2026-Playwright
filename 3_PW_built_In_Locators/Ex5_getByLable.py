import time

from playwright.sync_api import Page,expect

def test_getPlaceholderVal(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    page.wait_for_timeout(3000)

#to get the label locators we need to check whether label for and Id value should be same.
    page.get_by_label("email").fill("abcd@gmail.com")

    page.wait_for_timeout(3000)

