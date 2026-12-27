import time
from playwright.sync_api import Page
from Ex1_BankLoginPage import BankLoginPage
from Ex2_BankHomePage import BankHomePage
from Ex3_BackToLoginPage import BankToLoginPage

def test_BankApplication(page:Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm?ConnType=JDBC")
    time.sleep(2)

#Ex1_BankLoginPage class object
    login=BankLoginPage(page)
    login.enter_UserName("jhon")
    login.enter_Pasword("demo")
    login.click_LoginBtn()
    time.sleep(4)

#Ex2_BankHomePage class object
    home=BankHomePage(page)
    home.click_OpenNewAccBtn()
    home.select_AccType()
    home.select_ExistingAcc()
    home.clikc_NewAccCreateBtn()
    home.get_NewAccNumber()
    home.click_logoutBut()
    time.sleep(2)

#Ex3_BackToLoginPage
    logoPage=BankToLoginPage(page)
    logoPage.get_HomePageLogo()
    time.sleep(2)