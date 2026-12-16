import time

from playwright.sync_api import Page,expect

def test_InputFileds(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(2)
    name=page.locator("input#name")                                  #with CSS
    email=page.locator("//input[@id='email']")                       #with XPATH
    phone=page.locator("//input[@placeholder='Enter Phone']")        #xpath with Attribute

    expect(name).to_be_visible()
    expect(email).to_be_visible()
    expect(phone).to_be_visible()

    expect(name).to_be_enabled()
    expect(email).to_be_enabled()
    expect(phone).to_be_enabled()

    name.fill("AKSHAY")
    email.fill("akki@gmail.com")
    phone.fill("9922883377")

    valueFromInpute=name.input_value()
    print(valueFromInpute)

    time.sleep(5)

