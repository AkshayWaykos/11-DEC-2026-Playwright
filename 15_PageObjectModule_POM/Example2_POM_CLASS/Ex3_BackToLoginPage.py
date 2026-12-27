from playwright.sync_api import expect


class BankToLoginPage:
    __HomePageLogo= "img.logo"

    def __init__(self,page):
        self.page=page

    def get_HomePageLogo(self):
        Pagelogo=self.page.locator(self.__HomePageLogo)
        expect(Pagelogo).to_be_visible()
        print("Back To Home Page")
