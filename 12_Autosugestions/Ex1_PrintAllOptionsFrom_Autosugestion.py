import time

from playwright.sync_api import Page

def test_PrintAllOptionsFrom_AutoSuggestion(page : Page):

    page.goto("https://www.youtube.com/")
    time.sleep(2)
    page.locator("//input[@name='search_query']").fill("Tv 9 marathi")
    time.sleep(4)
    allOptionFromAutoSug=page.locator("//div[@class='ytSuggestionComponentLeftContainer']").all()
    time.sleep(2)
    for eachOption in allOptionFromAutoSug:
        textVal=eachOption.inner_text()
        print("Auto Suggestion =",textVal)
        time.sleep(1)
