import time

from playwright.sync_api import Page, expect

def test1_assertion(page : Page):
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

#Click radio button
def test2_assertion(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    male=page.locator("input#male")
    expect(male).not_to_be_checked()
    male.click()
    expect(male).to_be_checked()
    print("readio Button check")

def test3_assertion(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
#Get All Country Names
    AllOptions=page.locator("select#country")
    showAllCountry=AllOptions.all_text_contents()
    for eachOption in showAllCountry:
        print("Country Names =",eachOption.strip())
#get all Color Names
    AllColors=page.locator("select#colors")
    showAllColors=AllColors.all_text_contents()
    for eachColor in showAllColors:
        print("Colors Name =",eachColor.strip())

#New Tab button click
def test4_ClickNewTab(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    NewTab=page.locator("//button[text()='New Tab']")
    NewTab.click()
    page.wait_for_timeout(3000)
    page.go_back()

#Double Click
def test5_DoubleClick(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    copyText=page.locator("//button[text()='Copy Text']")
    copyText.click()
    page.wait_for_timeout(3000)
    afterDBclick=page.locator("//p[text()='Double click on button, the text from Field1 will be copied into Field2.']")
    showMsg=afterDBclick.all_text_contents()
    print(showMsg)
    page.wait_for_timeout(3000)

def test6_DragAndDrop(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(4)
    source=page.locator("div#draggable")
    time.sleep(4)
    destination=page.locator("div#droppable")
    time.sleep(4)
    source.drag_to(destination)
    time.sleep(5)

    



