import time
from playwright.async_api import Page
def test_openApp1(page : Page):
    page.goto("https://www.google.com/")
    print("Application 1 Opened")
    time.sleep(4)

def test_openApp2(page : Page):
    page.goto("https://www.facebook.com/")
    print("Application 2 Open")
    time.sleep(4)

def test_openApp3(page : Page):
    page.goto("https://www.instagram.com/")
    print("Application 3 Opened")
    time.sleep(4)

def test_openApp4(page : Page):
    page.goto("https://www.youtube.com/")
    print("Application 4 Opened")
    time.sleep(4)

#To Run the program parallel with set of test case.
#pytest -v -s 1_Setup/Test_OpenApp2.py --headed -n=2
#pytest -v -s 1_Setup/Test_OpenApp2.py --headed -n 2
#pytest -v -s 1_Setup/Test_OpenApp2.py --headed --numprocesses=4
#pytest -v -s 1_Setup/Test_OpenApp2.py --headed --numprocesses 4
