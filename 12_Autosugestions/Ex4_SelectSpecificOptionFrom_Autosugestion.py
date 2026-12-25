import time

from playwright.sync_api import Page, expect


def test_PrintAllAutoSug(page : Page):
    page.goto("https://www.youtube.com/")

    page.locator("//input[@name='search_query']").fill("Shivaji Maharaj")
    time.sleep(5)

    allOptions=page.locator("//div[@class='ytSuggestionComponentText ytSuggestionComponentScrollMargin']").fill("Shivaji Maharaj").all()
    expectText = "Chhatrapati Shivaji Maharaj"
    time.sleep(3)
    print("===============")
    for eachOption in allOptions:
        actualText = eachOption.inner_text()
        if actualText == expectText:
            eachOption.click()
            print(actualText)
            break
