

from playwright.sync_api import expect

class CheckoutOverview:
    __OverViewPageTitile = "//span[text()='Checkout: Overview']"
    __finishBtn          = "button#finish"
    __orderPlaceText     = "//h2[text()='Thank you for your order!']"
    __BackToHome         = "//button[text()='Back Home']"
    __Menu               = "//button[@id='react-burger-menu-btn']"
    __Logout             = "//a[@id='logout_sidebar_link']"

    def __init__(self,page):
        self.page=page


    def get_OverViewPageTitile(self):
        OverViewPageTitile=self.page.locator(self.__OverViewPageTitile)
        expect(OverViewPageTitile).to_have_text("Checkout: Overview ")

    def click_finishBtn(self):
        self.page.locator(self.__finishBtn).click()

    def get_OrerPlaceText(self):
        OrderPlaceText=self.page.locator(self.__orderPlaceText)
        expect(OrderPlaceText).to_have_text("Thank you for your order!")

    def click_BackToHomeBtn(self):
        self.page.locator(self.__BackToHome).click()

    def click_Menu(self):
        self.page.locator(self.__Menu).click()

    def click_LogOut(self):
        self.page.locator(self.__Logout ).click()
