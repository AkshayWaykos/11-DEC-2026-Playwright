
class BankLoginPage:
    __Username = "//input[@name='username']"
    __Password = "//input[@name='password']"
    __LogIn    = "//input[@class='button']"

    def __init__(self,page):
        self.page=page

    def enter_UserName(self,UserVal):
        self.page.locator(self.__Username).fill(UserVal)

    def enter_Pasword(self,PwdVal):
        self.page.locator(self.__Password).fill(PwdVal)

    def click_LoginBtn(self):
        self.page.locator(self.__LogIn).click()

