from playwright.sync_api import expect

class SwagLoabLoginPage:
    __UserName="input#user-name"
    __PassWord="input#password"
    __LoginBtn="input#login-button"

    def __init__(self,page):
        self.page=page

    def enter_userName(self,userVal):
        namefiled=self.page.locator(self.__UserName)
        expect(namefiled).to_be_visible()
        expect(namefiled).to_be_enabled()
        namefiled.fill(userVal)

    def enter_password(self,pwdVal):
        self.page.locator(self.__PassWord).fill(pwdVal)

    def clikc_loginBtn(self):
        self.page.locator(self.__LoginBtn).click()

