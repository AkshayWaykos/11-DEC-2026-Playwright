
from playwright.sync_api import Page

def test_getAllLink(page : Page):
    page.goto("https://www.facebook.com/")

    allLinkText=page.locator("//a")

    print("All Link Count = ",allLinkText.count())

    allText=allLinkText.all_text_contents()

    for eachLinkText in allText:
        print("Each Link Text= ", eachLinkText)

    page.close()