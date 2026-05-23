from selenium.webdriver.common.by import By

class BasePageLocators:
    image_locator = By.XPATH, "//span[text()='Click to Upload Photos or Drop / Paste It Here']"
    submit_buootn_loc = By.XPATH,"//div/a/span[text()='Check out our new product']"
    