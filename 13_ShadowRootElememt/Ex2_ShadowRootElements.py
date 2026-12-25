import time

from playwright.sync_api import Page


def test_ActionOn_ShadowDowElement(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")

#Mobile Text
    ShadoRootText1=page.locator("#shadow_host").locator(".info")
    textVal1=ShadoRootText1.all_text_contents()
    print(textVal1)

#Laptop Text

    ShadoRootText2 = page.locator("#shadow_host").locator("div#nested_shadow_content")
    textVal2 = ShadoRootText2.all_text_contents()
    print(textVal2)

#Blog link button

    page.locator("#shadow_host").locator("a[href='https://www.pavantestingtools.com/']").click()
    print("Blog Button Click")
    time.sleep(2)
    page.go_back()
    time.sleep(2)

#Input Box
    page.locator("#shadow_host").locator("input[type='text']").fill("AKSHAY")
    print("name Entered")
    time.sleep(2)
#Click on CheckBox
    page.locator("#shadow_host").locator("input[type='checkbox']").click()
    print("CheckBox Checked")
    time.sleep(2)

#Click on YouTube Link
    page.locator("//a[contains(text(),'Youtube')]").click()
    print("youtube Link Click")
    time.sleep(2)
    page.go_back()
    time.sleep(2)

#click on Browse button
    page.locator("#shadow_host").locator("input[type='file']").click()
    print("clicked on browse button")
    time.sleep(4)
    page.go_back()
    page.close()