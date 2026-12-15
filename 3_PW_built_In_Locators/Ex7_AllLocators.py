import re
import time

from playwright.sync_api import Page,expect

def test_allLocators(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    page.wait_for_timeout(5000)

#Get By Alt Text use when need to find the img or logo from screen.
    logo=page.get_by_alt_text("logo image")
    expect(logo).to_be_visible()
    print("Logo Code executed")

    time.sleep(5)

#To get the title from page we use get by title locators
    titleText=page.get_by_title("Home page link")
    expect(titleText).to_be_visible()
    print("Title Code executed")

#When placeholder through we need to find the locator we used get by placeholder.
    page.get_by_placeholder("Enter your full name").fill("AKSHAY WAYKOS")
    time.sleep(5)
    page.get_by_placeholder("Phone number (xxx-xxx-xxxx)").fill("889900112233")
    time.sleep(5)
    page.get_by_placeholder("Type your message here...").fill("Okkkkkkkkkkk")
    time.sleep(5)
    page.get_by_placeholder("Search products...").fill("ABCD....")
    time.sleep(5)
    print("Place Holder Locator")

#get TestID we use get by Test Id locators
    page.get_by_test_id("profile-name")
    print("TestID Code executed")

#get Label we use Get By Label
    page.get_by_label("email").fill("abcd@gmail.com")

    page.get_by_label("password").fill("1234321")
    print("Label Code executed")

#get Text we use Get By Text
    text=page.get_by_text("This paragraph contains some important text that you might want to locate.")
    expect(text).to_be_visible()

    print("Text Code executed")

def test2_locators(page : Page):
    page.goto("https://www.flipkart.com/")
    time.sleep(4)

    expect(page.get_by_text("Location not set")).to_be_visible()        # Check Full Text
    expect(page.get_by_text("Location not")).to_be_visible()            # Check partial text
    expect(page.get_by_text(re.compile(".*Location.*"))).to_be_visible() # check Partial Text using RE

    print("Text Code executed with Diff Approached")