import time
from playwright.sync_api import Page,expect

#Heading
def test_heading(page : Page):
   page.goto("https://testautomationpractice.blogspot.com/")
   headingOfPage=page.get_by_role("heading",name= "Automation Testing Practice")
   expect(headingOfPage).to_be_visible()
   print("checked the HEADING of Page")

#button
def test_button(page : Page):
   page.goto("https://testautomationpractice.blogspot.com/")
   button=page.get_by_role("button",name="start")
   button.click()
   print("Clicked on START button")
#Textbox
def test_textBox(page : Page):
   page.goto("https://testautomationpractice.blogspot.com/")
   nameText=page.get_by_role("textbox" , name="name")
   nameText.fill("Akshay")
   print("Enter Name in Name filed")
#Link
def test_click(page : Page):
   page.goto("https://testautomationpractice.blogspot.com/")
   linkText=page.get_by_role("link" , name ="Udemy Courses")
   linkText.click()
   print("Clicked On Udemy Courses option")
   page.go_back()
   print("Go to Back page")

#searchBox
def test_searchBox(page : Page):
   page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
   page.wait_for_timeout(8000)
   seacrhBox=page.get_by_role("searchbox",name="text")
   seacrhBox.fill("ABCD")
   page.wait_for_timeout(8000)
   Btn=page.get_by_role("button", name="submit")
   Btn.click()
   page.wait_for_timeout(8000)
   expect(Btn).to_be_visible()
   print("Search Button")

#Checkbox
def test_checkbox(page : Page):
   page.goto("https://testautomationpractice.blogspot.com/")
   checkBox=page.get_by_role("checkbox", name="sunday")
   checkBox.click()
   print("CheckBox clicked")
#Radio
def test_radioBtn(page : Page):
   page.goto("https://testautomationpractice.blogspot.com/")
   redioBtn=page.get_by_role("radio" ,name="Male").first
   redioBtn.click()
   print("Radio Button clicked")
#combobox
def test_combobox(page : Page):
   page.goto("https://testautomationpractice.blogspot.com/")
   time.sleep(2)
   comboBox=page.get_by_role("combobox" , name="Countr:")
   comboBox.select_option("India")
   comboBox.click()
   print("select india from drop-down")

#img
def test_ImgLocators(page : Page):
   page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
   time.sleep(2)
   logo=page.get_by_role("img",name="logo image")
   expect(logo).to_be_visible()
   print("Img Found on page")

#Row
def test_tableRow(page : Page):
   page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
   time.sleep(2)
   rowName=page.get_by_role("row" , name="Learn JS")
   expect(rowName).to_be_visible()
   print("Table row print")
   time.sleep(5)

