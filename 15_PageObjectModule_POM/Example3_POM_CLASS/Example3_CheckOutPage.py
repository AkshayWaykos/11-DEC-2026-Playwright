

class checkOut:
    __Checkout = "//button[text()='Checkout']"

    def __init__(self,page):
        self.page=page

    def click_checkout(self):
        self.page.locator(self.__Checkout).click()


