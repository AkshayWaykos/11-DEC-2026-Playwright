
class Guru99BankHomePage:
    __MiniStat  = "//a[text()='Mini Statement']"
    __AccNo     = "//select[@name='accountno']"
    __logoutBtn = "//a[text()='Log out']"


    def __init__(self,page):
        self.page=page

    def click_miniStatement(self):
        self.page.locator(self.__MiniStat).click()

    def select_AccNo(self):
        self.page.locator(self.__AccNo).select_option(index=[3])

    #Back to main screen and click on logout button.

    def select_LogoutBtn(self):
        self.page.locator(self.__logoutBtn).click()
