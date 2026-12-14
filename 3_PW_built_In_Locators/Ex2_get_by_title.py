import time

from playwright.sync_api import Page,expect

def test_verifyElement(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

    homeElement=page.get_by_title("Home page link")
    expect(homeElement).to_have_text("Home")

    htmlElement=page.get_by_title("HyperText Markup Language")
    expect(htmlElement).to_have_text("HTML")

    otherElement=page.get_by_title("Tooltip text")
    expect(otherElement).to_have_text("This text has a tooltip")

    #get Application logo
    logo=page.get_by_alt_text("logo image").nth(0)
    expect(logo).to_be_visible()


    time.sleep(5)
