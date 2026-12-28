
from playwright.sync_api import expect

class YourCartPageClass:
    __pageTitle= "//span[text()='Your Cart']"
    __checkOut = "//button[text()='Checkout']"

    def __init__(self,page):
        self.page=page

    def get_pageTitle(self):
        PageTitle=self.page.locator(self.__pageTitle)
        expect(PageTitle).to_have_text("Your Cart")

    def clikc_checkOut(self):
        self.page.locator(self.__checkOut).click()

