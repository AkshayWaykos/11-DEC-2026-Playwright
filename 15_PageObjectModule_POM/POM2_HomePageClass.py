from playwright.sync_api import expect

class SwagLabHomePage:
    __logoText=".app_logo"

    def __init__(self ,page):
        self.page=page

    def getAppLogo(self,expLogoText):
        logoText=self.page.locator(self.__logoText)
        expect(logoText).to_be_visible()
        expect(logoText).to_have_text(expLogoText)

        print("Application Logo Name=",logoText)

