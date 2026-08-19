from selenium.webdriver.common.by import By

class CheckoutPage:
    CHECKOUT_BUTTON = (By.ID, "checkout")
    FIRST_NAME_BOX = (By.ID, "first-name")
    LAST_NAME_BOX = (By.ID, "last-name")
    ZIP_CODE_BOX = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    CONFIRMATION_HEADER = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver

    def go_to_checkout(self):
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()

    def fill_info(self, first_name, last_name, zip_code):
        self.driver.find_element(*self.FIRST_NAME_BOX).send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME_BOX).send_keys(last_name)
        self.driver.find_element(*self.ZIP_CODE_BOX).send_keys(zip_code)

    def continue_to_overview(self):
        self.driver.find_element(*self.CONTINUE_BUTTON).click()

    def finish_order(self):
        self.driver.find_element(*self.FINISH_BUTTON).click()

    def get_error_text(self):
        return self.driver.find_element(*self.ERROR_MESSAGE).text

    def get_confirmation_text(self):
        return self.driver.find_element(*self.CONFIRMATION_HEADER).text