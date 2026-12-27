
class StoreLoginPage:

    __UserName = "//input[@placeholder='Enter Username']"
    __Password = "//input[@placeholder='Enter Password']"
    __Login    = "//button[text()='Login']"

    def __init__(self,page):
        self.page=page

    def enter_userName(self,userVal):
        self.page.locator(self.__UserName).fill(userVal)

    def enter_password(self,pwdVal):
        self.page.locator(self.__Password).fill(pwdVal)

    def click_loginBtn(self):
        self.page.locator(self.__Login).click()
