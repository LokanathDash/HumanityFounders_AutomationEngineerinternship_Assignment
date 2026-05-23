from pages.basepage import PimEyesPage
from utils.api_ststuscheck import check_status_code

def test_image_handel(driver):
    page = PimEyesPage(driver)

    # Check API Status Code
    check_status_code()

     # Open Website
    page.open_website()
    assert "pimeyes" in driver.title.lower()

    # Wait for Manual Captcha
    page.captcha_wait()

    # Upload Image
    page.upload_image()

    upload_element = driver.find_element(
        "xpath",
        "//input[@type='file']"
    )
    assert upload_element.get_attribute("type") == "file"


