import time

from playwright._impl import file_chooser
from playwright.sync_api import Page

def test6_DragAndDrop(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    time.sleep(4)
    SingleFileUpload=page.locator("#singleFileInput").set_input_files("C:\\Users\\Admin\\Downloads\\DemoFIleFOrUpload.png.txt")
    time.sleep(4)
    page.get_by_role("button", name="Upload Single File").click()
    time.sleep(4)
    print("Uploaded Done")