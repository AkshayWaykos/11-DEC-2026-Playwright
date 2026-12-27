import time
from playwright.sync_api import Page

class BankHomePage:
    __openNewAcc  = "//a[text()='Open New Account']"
    __AccType     = "//select[@id='type']"
    __existingAcc = "//select[@id='fromAccountId']"
    __NewAccBtn   = "//input[@class='button']"
    __CreatedAccNo = "//*[@id='newAccountId']"
    __LogOutBtn   = "//a[text()='Log Out']"

    def __init__(self,page):
        self.page=page

    def click_OpenNewAccBtn(self):
        self.page.locator(self.__openNewAcc).click()

    def select_AccType(self):
        self.page.locator(self.__AccType).select_option(label="SAVINGS")

    def select_ExistingAcc(self):
        self.page.locator(self.__existingAcc).select_option(index=0)

    def clikc_NewAccCreateBtn(self):
        self.page.locator(self.__NewAccBtn).click()
        time.sleep(2)

    def get_NewAccNumber(self):
        NewAccNo=(self.page.locator(self.__CreatedAccNo)).inner_text()
        time.sleep(4)
        print("Your new account number :", NewAccNo)
        time.sleep(2)

    def click_logoutBut(self):
        self.page.locator(self.__LogOutBtn).click()




