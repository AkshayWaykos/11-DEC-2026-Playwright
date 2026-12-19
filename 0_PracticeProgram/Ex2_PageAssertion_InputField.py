
from playwright.sync_api import Page, expect

def test_assertion(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
#Name
    name=page.locator("input#name")
    name.fill("AKSHAY")
    expect(name).to_be_visible()
#Mail id
    mail=page.locator("input#email")
    mail.fill("akshay@gmail.com")
    expect(mail).to_be_visible()
#Phone no
    phone=page.locator("#phone")
    phone.fill("9922883377")
    expect(phone).to_be_visible()

#Click START button and check assertion for STOP button
    page.wait_for_timeout(5000)
    StartButton=page.get_by_role("button" , name= "START")
    StartButton.click()
    page.wait_for_timeout(5000)
    expect(page.get_by_role("button" ,name ="STOP")).to_be_visible()
    print("Assertion Passed")

    page.close()