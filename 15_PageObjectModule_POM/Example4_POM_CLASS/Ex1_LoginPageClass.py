
from playwright.sync_api import Page

class Guru99BankLoginPage:
    __UserID="//input[@name='uid']"
    __Password="//input[@name='password']"
    __Login_Btn="//input[@name='btnLogin']"

    def __init__(self,page):
        self.page=page

    def enter_UserID(self,userVal):
        self.page.locator(self.__UserID).fill(userVal)

    def enter_password(self,passVal):
        self.page.locator(self.__Password).fill(passVal)

    def click_loginBtn(self):
        self.page.locator(self.__Login_Btn).click()