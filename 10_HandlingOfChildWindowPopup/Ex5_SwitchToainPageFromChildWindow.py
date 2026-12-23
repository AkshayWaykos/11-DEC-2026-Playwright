from asyncio import wait

from playwright.sync_api import Page

def test_SwitchToainPageFromChildWindow(page : Page):

    page.goto("https://skpatro.github.io/demo/links/")
#New Tab
    with page.expect_popup() as NewTab:
        page.locator("//input[@name='NewTab']").click()

    ChildWindow=NewTab.value
    ChildWindow.wait_for_load_state()

    ChildWindow.wait_for_timeout(2000)

    ChildWindow.locator("(//span[text()='Training'])[1]").click()
#NewWindow
    with page.expect_popup() as NewWindow:
        page.locator("//input[@name='NewWindow']").click()

    MainWHindow=NewWindow.value
    MainWHindow.wait_for_load_state()

    MainWHindow.wait_for_timeout(2000)

    page.close()