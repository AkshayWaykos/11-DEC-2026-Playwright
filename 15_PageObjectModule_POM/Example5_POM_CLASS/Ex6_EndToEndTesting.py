import time

from playwright.sync_api import Page,expect
from Ex1_LoginPageClass import LoginClass
from Ex2_HomePageClass import HomePageClass
from Ex3_YourCartPageClass import YourCartPageClass
from Ex4_CheckoutYourInformation import CheckoutYourInformation
from Ex5_CheckoutOverviewAndFinish import CheckoutOverview



def test_EndToEntTesting(page : Page):
    page.goto("https://www.saucedemo.com/")
    time.sleep(2)
#LoginPage
    loginPageObj=LoginClass(page)
    loginPageObj.enter_userName("standard_user")
    loginPageObj.enter_Password("secret_sauce")
    loginPageObj.click_Login()
    time.sleep(2)
#HomePage
    homePageObj=HomePageClass(page)
    homePageObj.get_logo()
    homePageObj.clikcFor_Prod1()
    homePageObj.clikcFor_Prod2()
    homePageObj.clikcFor_Prod3()
    homePageObj.clikcFor_cartContainer()
    time.sleep(2)
#Your Cart Page
    yourPageObj=YourCartPageClass(page)
    yourPageObj.get_pageTitle()
    yourPageObj.clikc_checkOut()
    time.sleep(2)
#Checkout Your Information Page
    checkOutPageObj=CheckoutYourInformation(page)
    checkOutPageObj.get_YourPageTitle()
    checkOutPageObj.enter_FirstName("AKSHAY")
    checkOutPageObj.enter_LastName("Jadhav")
    checkOutPageObj.enter_PCode("443203")
    checkOutPageObj.click_ContinueBtn()
    time.sleep(2)
#Checkout Overview
    overviewPageObj=CheckoutOverview(page)
    overviewPageObj.get_OverViewPageTitile()
    overviewPageObj.click_finishBtn()
    overviewPageObj.get_OrerPlaceText()
    overviewPageObj.click_BackToHomeBtn()
    overviewPageObj.click_Menu()
    overviewPageObj.click_LogOut()
    time.sleep(4)

    page.close()