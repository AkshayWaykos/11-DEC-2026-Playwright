import time

from playwright._impl import page
from playwright.sync_api import Page,expect

#diff ways to select option (Text, value, index)
# 1.1 Select option -> #Text

def test_SelectThruText1(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    CounteyIndia=page.locator("select#country").select_option("India")
    print(CounteyIndia)
    time.sleep(4)

def test_SelectThruText2(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(4)
    CountryJapan=page.locator("#country").select_option(label="Japan")
    print(CountryJapan)

def test_SelectThruValue(page: Page):
# 1.2 Select option -> #Value
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(3)
    colorName1=page.locator("select#colors").select_option("blue")
    print(colorName1)
    colorName2=page.locator("select#colors").select_option("green")
    print(colorName2)


# 1.3 Select option -> #Index
def test_SelectThruIndex(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(3)
    showCountey=page.locator("#country").select_option(index=5)
    print(showCountey)

    print("---2: Count total no of options----")

def test_CheckCountThruSelect(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(3)
    allOptions=page.locator("select#country>option")
    showCount=allOptions.count()
    print("Total Country list count =",showCount)

    print("---3: Print all option text----")

    allText=allOptions.all_text_contents()

    for eachText in allText:
        print("County Name =" , eachText.strip())


#Note:- We don't any method to verify which options is selected in python/Java-PW
   # we have method in JS
   #why they have not provided this assertion - in pytest/TextNg we have seperate assertion
   # In TypeScript & JS we have assertion concept their (form chai library - we can do value based assertions)



