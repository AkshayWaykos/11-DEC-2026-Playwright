
class LoginClass:
    __UserName="input#user-name"
    __Password="input#password"
    __LoginBtn="input#login-button"

    def __init__(self,page):
        self.page=page

    def enter_userName(self,userVal):
        self.page.locator(self.__UserName).fill(userVal)   #standard_user

    def enter_Password(self,pwdVal):
        self.page.locator(self.__Password).fill(pwdVal)   #secret_sauce

    def click_Login(self):
        self.page.locator(self.__LoginBtn).click()



