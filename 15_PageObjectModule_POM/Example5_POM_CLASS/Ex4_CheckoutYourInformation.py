

from playwright.sync_api import expect

class CheckoutYourInformation:
    __YourPageTitle  = "//span[text()='Checkout: Your Information']"
    __Fname          = "input#first-name"
    __LName          = "input#last-name"
    __Pcode          = "input#postal-code"
    __ContiuneBtn    = "input#continue"


    def __init__(self,page):
        self.page=page

    def get_YourPageTitle(self):
        YourPageTitle=self.page.locator(self.__YourPageTitle)
        expect(YourPageTitle).to_have_text("Checkout: Your Information")

    def enter_FirstName(self,FNameVal):
        self.page.locator(self.__Fname).fill(FNameVal)

    def enter_LastName(self,LNameVal):
        self.page.locator(self.__LName).fill(LNameVal)

    def enter_PCode(self,PCodeVal):
        self.page.locator(self.__Pcode).fill(PCodeVal)

    def click_ContinueBtn(self):
        self.page.locator(self.__ContiuneBtn).click()
