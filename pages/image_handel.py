

import time

from pages.basepage import basepage


class images_handel(basepage):
    def __init__(self, driver):
        super().__init__(driver)

    def click_image(self):
        image = self.driver.find_element_by_xpath("//div/div/span[text()='Click to Upload Photos or Drop / Paste It Here']")
        image.click()
        time.sleep(5)
    