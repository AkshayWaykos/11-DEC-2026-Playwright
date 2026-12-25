import time

from playwright.sync_api import Page, expect


def test_PrintAllOptionsFrom_AutoSuggestion(page : Page):

    page.goto("https://www.youtube.com/")
    time.sleep(2)
    page.locator("//input[@name='search_query']").fill("Tv 9 marathi")
    time.sleep(4)
    allOptionFromAutoSug=page.locator("//div[@class='ytSuggestionComponentLeftContainer']").all()
    expectText = "tv9 marathi live.com rohit pawar"
    time.sleep(3)
    for eachOption in allOptionFromAutoSug:
        actualText=eachOption.inner_text()
        if actualText == expectText:
            eachOption.click()
            print(actualText)
            break

    time.sleep(2)
