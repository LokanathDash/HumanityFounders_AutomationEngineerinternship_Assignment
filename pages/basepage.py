import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.basepage_locators import BasePageLocators


class PimEyesPage:

    def __init__(self, driver):
        self.driver = driver

    def open_website(self):
        self.driver.get("https://pimeyes.com/en")
        time.sleep(5)

    def captcha_wait(self):
        print("Solve captcha manually")
        time.sleep(10)

    def upload_image(self, path=r"F:\4fd39df9-9d13-4be3-9488-09e77e1caeb9.jpg"):

        # Wait and click upload area
        upload_area = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(
            BasePageLocators.image_locator
        ))
        upload_area.click()

        # Wait for file input element
        input_el = WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "input[type='file']"))
        )

        # Upload file
        input_el.send_keys(path)
        print("file uploaded")

# Wait for captcha container
        shadow_host = WebDriverWait(self.driver, 20).until(
            EC.presence_of_element_located(
                (
                    By.CSS_SELECTOR,
                    ".prosopo-checkbox"
                )
            )
        )

        time.sleep(3)

# Click checkbox inside shadow root using JavaScript
        self.driver.execute_script("""

            const shadowHost = arguments[0];

            const shadowRoot = shadowHost.shadowRoot;

            if (!shadowRoot) {
                return;
            }

            const checkbox = shadowRoot.querySelector(
                "input[type='checkbox']"
            );

            if (checkbox) {
                checkbox.click();
            }

        """, shadow_host)

        print("Captcha checkbox clicked")

        time.sleep(5)

# Wait until Start Search button is clickable
        start_search = WebDriverWait(self.driver, 60).until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//span[text()='Start Search']"
                )
            )
        )

# Scroll to button
        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            start_search
        )

        time.sleep(2)

        # Click Start Search
        start_search.click()

        print("Start Search clicked")

        time.sleep(10)


