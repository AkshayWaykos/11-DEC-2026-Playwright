import time
from time import sleep

from playwright.sync_api import Page

class HomePage:
    __Product1="(//div[@class='p-4 space-y-4'])[1]"
    __AddToCart1="//span[text()='Add to Cart']"

    __Product2="//h3[text()='Mens Cotton Jacket']"
    __AddToCart2="//span[text()='Add to Cart']"

    __Product3="//h3[text()='Mens Casual Slim Fit']"
    __AddToCart3="//span[text()='Add to Cart']"

    __cartBtn="//a[@href='/cart']"

    def __init__(self,page):
        self.page=page

#Product 1 Select and add to card
    def selec_Prod1(self):
        self.page.locator(self.__Product1).click()

    def click_addToCart1(self):
        self.page.locator(self.__AddToCart1).click()
        time.sleep(2)

#BackToHome Page
    #Product 2
    def selec_Prod2(self):
        self.page.locator(self.__Product2).click()

    def click_addToCart2(self):
        self.page.locator(self.__AddToCart2).click()
        time.sleep(2)
#BackToHome Page
    #Product 3
    def selec_Prod3(self):
        self.page.locator(self.__Product3).click()

    def click_addToCart3(self):
        self.page.locator(self.__AddToCart3).click()
        time.sleep(2)
#Click on Cart Button
    def Click_cartBtn(self):
        self.page.locator(self.__cartBtn).click()
        time,sleep(2)




