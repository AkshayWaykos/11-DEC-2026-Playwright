from playwright.sync_api import Page

def handle_alrt(dialog):               #pop-up handle without Lambda method
    print("Alert message:", dialog.message)
    dialog.accept()

def test_DoubleClick(page : Page):
    page.goto("https://demo.guru99.com/test/simple_context_menu.html")

    # Register/monitor alert handler
    page.on("dialog",handle_alrt)
    page.wait_for_timeout(2000)

    # Identify Double Click button
    button=page.locator("//button[text()='Double-Click Me To See Alert']")

    # Perform double click
    button.dblclick()
    page.wait_for_timeout(2000)

#Note - Before Perform the Operation on double click button we need to handle that pop-up

# f1() – User-defined function.
# dialog – Receives the alert object.
# dialog.accept() – Clicks OK on the alert.
# dialog.message - gettext from alert popup
