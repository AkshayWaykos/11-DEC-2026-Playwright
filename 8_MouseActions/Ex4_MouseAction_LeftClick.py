from playwright.sync_api import Page

def test_RightClick(page : Page):
    page.goto("https://www.flipkart.com/")
    page.set_viewport_size({"width" : 1111 , "height" : 1000})
    page.wait_for_timeout(5000)

    #Click on close button
    page.locator("//span[@class='b3wTlE']").click()
    page.wait_for_timeout(3000)

    locationBtn=page.locator("//div[text()='Select delivery location']")
#To do the Left clikc we use below method.
    page.wait_for_timeout(3000)
    locationBtn.click()

    page.wait_for_timeout(4000)
    page.close()
