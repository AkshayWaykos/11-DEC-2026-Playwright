from playwright.sync_api import Page

def test_RightClick(page : Page):
    page.goto("https://www.flipkart.com/")
    page.wait_for_timeout(5000)

    #Click on close button
    page.locator("//span[@class='b3wTlE']").click()
    page.wait_for_timeout(3000)

    location=page.locator("//div[text()='Select delivery location']")
#to do the right click we use below method
    location.click(button="right")

    page.wait_for_timeout(3000)
    page.close()



