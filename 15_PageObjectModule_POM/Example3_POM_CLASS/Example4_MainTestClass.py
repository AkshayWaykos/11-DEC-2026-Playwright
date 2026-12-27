import time
from playwright.sync_api import Page
from Example1_LoginPage import StoreLoginPage
from Example2_HomePage import HomePage
from Example3_CheckOutPage import checkOut

def test_MainClass(page: Page):
    page.goto("https://letcode.in/login")
    time.sleep(2)

    login=StoreLoginPage(page)
    login.enter_userName("mor_2314")
    login.enter_password("83r5^_")
    login.click_loginBtn()
    time.sleep(2)
#Product 1
    home=HomePage(page)
    home.selec_Prod1()
    home.click_addToCart1()
    time.sleep(2)
    page.go_back()
    time.sleep(4)
#Product 2
    home.selec_Prod2()
    home.click_addToCart2()
    time.sleep(2)
    page.go_back()
    time.sleep(4)
#Product 3
    home.selec_Prod3()
    home.click_addToCart3()
    time.sleep(2)
    page.go_back()
    time.sleep(4)
#Click on Cart button
    home.Click_cartBtn()
    time.sleep(5)

#Checkout Page
    checkObj=checkOut(page)
    checkObj.click_checkout()
    time.sleep(2)
    page.once("dialog", lambda dialog: dialog.accept())
    time.sleep(2)
