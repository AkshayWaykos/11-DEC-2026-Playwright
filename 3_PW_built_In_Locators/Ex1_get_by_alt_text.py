from playwright.sync_api import Page,expect

def test_altText(page : Page):
    page.goto("https://www.flipkart.com/")

    logo= page.get_by_alt_text("Image").nth(3)

    expect(logo).to_be_visible()

    print("Get AirPlan img")
