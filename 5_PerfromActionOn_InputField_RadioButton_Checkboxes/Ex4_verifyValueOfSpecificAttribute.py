

from playwright.sync_api import Page,expect

def test_verifyValueOfSpecificAttribute(page : Page):
    page.goto("https://testautomationpractice.blogspot.com")

    # 3: check attr value of element
    nameLengthVerify  = page.locator("input#name")
    emailLengthVerify = page.locator("input#email")
    phoneLenghtVerify = page.locator("input#phone")

    expect(nameLengthVerify).to_have_attribute("maxlength", "15")  # PW assertion
    expect(emailLengthVerify).to_have_attribute("maxlength", "25")  # PW assertion
    expect(phoneLenghtVerify).to_have_attribute("maxlength" , "10")    #PW assertion

    #get any attribute value
    NamelLength = nameLengthVerify.get_attribute("maxlength")
    print("Max Length= ", NamelLength)
    assert NamelLength == "15"

    emailLength = emailLengthVerify.get_attribute("maxlength")
    print("Max Length= ", emailLength)
    assert emailLength == "25"

    PhoneLength=phoneLenghtVerify.get_attribute("maxlength")
    print("Max Length= ", PhoneLength)
    assert PhoneLength=="10"





