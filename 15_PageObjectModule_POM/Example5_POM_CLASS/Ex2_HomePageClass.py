
from playwright.sync_api import Page,expect

class HomePageClass:
    __logo          = "div.app_logo"
    __Product1      = "button#add-to-cart-sauce-labs-backpack"
    __Product2      = "button#add-to-cart-sauce-labs-bike-light"
    __Product3      = "button#add-to-cart-sauce-labs-onesie"
    __cartContainer = "div#shopping_cart_container"

    def __init__(self,page):
        self.page=page

    def get_logo(self):
        appLogo=self.page.locator(self.__logo)
        expect(appLogo).to_have_text("Swag Labs")

    def clikcFor_Prod1(self):
        self.page.locator(self.__Product1).click()

    def clikcFor_Prod2(self):
        self.page.locator(self.__Product2).click()

    def clikcFor_Prod3(self):
        self.page.locator(self.__Product3).click()

    def clikcFor_cartContainer(self):
        self.page.locator(self.__cartContainer).click()
