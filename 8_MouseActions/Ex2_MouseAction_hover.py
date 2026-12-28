from playwright.sync_api import Page

def test1_MouseAction(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.wait_for_timeout(4000)

    pointMe=page.locator("//button[text()='Point Me']")
    page.wait_for_timeout(4000)

    pointMe.hover()

    page.wait_for_timeout(4000)

    laptopBtn=page.locator("//a[text()='Laptops']")
    text=laptopBtn.inner_text()
    print(text)

    page.wait_for_timeout(4000)

    laptopBtn.click()

    page.wait_for_timeout(4000)
