import time
from playwright.sync_api import Page,expect


def test_Locator7_get_by_Role(page:Page):
   page.goto("https://testautomationpractice.blogspot.com/")
   time.sleep(5)
#Heading
   headingOfPage=page.get_by_role("heading",name= "Automation Testing Practice")
   expect(headingOfPage).to_be_visible()
   print("checked the HEADING of Page")

   button=page.get_by_role("button",name="start")
   button.click()
   print("Clicked on START button")
#Textbox
   nameText=page.get_by_role("textbox" , name="name")
   nameText.fill("Akshay")
   print("Enter Name in Name filed")
#Link
   linkText=page.get_by_role("link" , name ="Udemy Courses")
   linkText.click()
   print("Clicked On Udemy Courses option")
   page.go_back()
   print("Go to Back page")
#Checkbox
   checkBox=page.get_by_role("checkbox", name="sunday")
   checkBox.click()
   print("CheckBox clicked")
#Radio

   redioBtn=page.get_by_role("radio" ,name="Male").first
   redioBtn.click()
   print("Radio Button clicked")
#combobox
   time.sleep(2)
   comboBox=page.get_by_role("combobox" , name="Country:")
   comboBox.select_option("India")
   comboBox.click()
   print("select india from drop-down")


   time.sleep(5)