import time
from playwright.sync_api import Page

def test_NestedFrame_To_MainFrame(page :Page):
    page.goto("https://codecaf.com/qa-playground/#nested-iframes")

#Get Outer Frame Text
    OuterFrame=page.frame_locator("iframe#outer-frame")
    OuterText=OuterFrame.locator("//p[text()='This is the outer frame (#outer-frame).']").inner_text()
    print("Outer Frame Text =" ,OuterText)
    time.sleep(2)

#Get Inner Frame Text
    InnerFrame=OuterFrame.frame_locator("iframe#inner-frame")
    InnerText=InnerFrame.locator("//p[text()='This is the innermost frame (#inner-frame).']").inner_text()
    print("Inner Frame Text =" ,InnerText)
    time.sleep(2)

#Click on Nester Button
    InnerFrame.locator("button#nested-btn").click()

    time.sleep(2)