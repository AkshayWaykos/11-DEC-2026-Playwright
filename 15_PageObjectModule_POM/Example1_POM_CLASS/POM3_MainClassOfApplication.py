import time

from playwright.sync_api import Page
from POM1_LoginPageClass import SwagLoabLoginPage
from POM2_HomePageClass import SwagLabHomePage

def test_LoginApplication(page : Page):
    page.goto("https://www.saucedemo.com/")
    time.sleep(5)

# POM1 CLASS obj creation and Methods calling
    loginObj=SwagLoabLoginPage(page)
    loginObj.enter_userName("standard_user")
    loginObj.enter_password("secret_sauce")
    loginObj.clikc_loginBtn()

    time.sleep(5)
#POM2 CLASS obj creation and Methods calling
    homeObj=SwagLabHomePage(page)
    homeObj.getAppLogo("Swag Labs")
    time.sleep(5)

    page.close()
