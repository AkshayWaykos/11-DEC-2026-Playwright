import time

from playwright.sync_api import Page

def test_PrintAllAutoSug(page : Page):
    page.goto("https://www.youtube.com/")

    page.locator("//input[@name='search_query']").fill("Shivaji Maharaj")
    time.sleep(5)

    AllSugTextVal=page.locator("//div[@class='ytSuggestionComponentText ytSuggestionComponentScrollMargin']")
    print(AllSugTextVal.count())

    AllSug=AllSugTextVal.all()
    time.sleep(2)

    for eachSugText in AllSug:
        print(eachSugText.inner_text())
        time.sleep(1)
