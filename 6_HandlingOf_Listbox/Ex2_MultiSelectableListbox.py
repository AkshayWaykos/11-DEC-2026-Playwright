from playwright.sync_api import Page,expect
from pygments.styles.lightbulb import COLORS

# 3 ways to select option (Text/label, value, index)

def test_MultiSelectTable(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    Colors=page.locator("select#colors")
    # 1.1 Select option -> #Text or label
    selectedColor=Colors.select_option(["Red", "Blue"])
    print("Selected Color From List =",selectedColor)

    # 1.2 Select option -> #value
def test_MultiSelectThruValue(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    Colors = page.locator("select#colors")
    selectedColor2=Colors.select_option(["yellow" , "white" , "green"])
    print(selectedColor2)


def test_MultiSelectThruIndex(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    Colors = page.locator("select#colors")
    Index=Colors.select_option(index=[1,3,4])
    print(Index)

    page.wait_for_timeout(9000)