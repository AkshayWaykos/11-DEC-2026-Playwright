import time,re

from playwright.sync_api import Page,expect

def test_getPlaceholderVal(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    page.wait_for_timeout(3000)

#Approach -1
    text=page.get_by_text("List item 1")
    expect(text).to_be_visible()

#Approach -2
    expect(page.get_by_text("List item 1")).to_be_visible()    #Full Text

    expect(page.get_by_text("List item 1")).to_be_visible()    #Partial Text


def test_test_getByText2_withRegularExpression(page:Page):
   page.goto("https://www.flipkart.com/")
   time.sleep(5)

   #Apr2:-
   expect(page.get_by_text("Select delivery location")).to_be_visible()    # Check Full Text
   expect(page.get_by_text("Select delivery")).to_be_visible()             # Check partial text
   expect(page.get_by_text(re.compile(".*delivery.*"))).to_be_visible()    # check Partial Text using RE
   #it Checks text like before delivery and after delivery it can be anything
