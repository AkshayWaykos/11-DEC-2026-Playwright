import time

from playwright.sync_api import Page,expect

def test_getPlaceholderVal(page : Page):
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    page.wait_for_timeout(3000)

    name=page.get_by_test_id("profile-name")
    expect(name).to_have_text("John Doe")

    page.wait_for_timeout(3000)

    email=page.get_by_test_id("profile-email")
    expect(email).to_have_text("john.doe@example.com")

    editBtn=page.get_by_test_id("edit-profile-btn")
    expect(editBtn).to_have_text("Edit Profile")

    page.wait_for_timeout(3000)
