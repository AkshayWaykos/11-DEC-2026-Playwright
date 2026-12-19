from playwright.sync_api import Page

def test_MultiSelectTable_TEXT(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    Colors=page.locator("select#colors")
    selectedColor=Colors.select_option(["Red" , "Blue" , "Green" ])         #TEXT
    print("Selected Color From List thru TEXT=", selectedColor)

def test_MultiSelectTable_VALUE(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    Colors2=page.locator("select#colors")
    selectedColor2=Colors2.select_option(["red" , "blue" , "green" ])         #VALUE
    print("Selected Color From List thru VALUE=", selectedColor2)

def test_MultiSelectTable_INDEX(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    Colors3=page.locator("select#colors")
    selectedColor3=Colors3.select_option(index=[1,2,4])         #INDEX
    print("Selected Color From List thru INDEX=", selectedColor3)


def test_DE_SelectTable_INDEX(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    Colors4=page.locator("select#colors")
    selectedColor4=Colors4.select_option(index=[4])         #INDEX
    print("De_Selected Color From List thru INDEX=", selectedColor4)
