import time
from playwright.sync_api import Page
from Ex1_LoginPageClass import Guru99BankLoginPage
from Ex2_HomePageClass import Guru99BankHomePage

def test_Guru99Bank(page : Page):
    page.goto("https://demo.guru99.com/Agile_Project/Agi_V1/index.php")
    time.sleep(2)

#LoginPage
    loging=Guru99BankLoginPage(page)
    loging.enter_UserID("1303")
    loging.enter_password("Guru99")
    loging.click_loginBtn()
#HomePage
    home=Guru99BankHomePage(page)
    home.click_miniStatement()
    home.select_AccNo()
    time.sleep(2)
    page.go_back()
    time.sleep(2)
    page.once("dialog", lambda dialog: dialog.accept())
    time.sleep(2)
    home.select_LogoutBtn()
    time.sleep(5)

