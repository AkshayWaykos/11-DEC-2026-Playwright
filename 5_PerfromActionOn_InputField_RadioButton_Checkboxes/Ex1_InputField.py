import time

from playwright.sync_api import Page,expect

def test_Ex1_InputField1(page:Page):
   page.goto("https://testautomationpractice.blogspot.com")
   time.sleep(4)


   name=page.locator("input#name")

   # 1: check visibility/presence of element
   expect(name).to_be_visible()

   # 2: Enable of not
   expect(name).to_be_enabled()

   # fill value
   name.fill("Akshay")

   # get value from inputText
   valueFromInpField=name.input_value()
   print(valueFromInpField)
   time.sleep(5)