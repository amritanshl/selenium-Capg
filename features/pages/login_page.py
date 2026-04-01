from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):
    URL = "https://acme-test.uipath.com/login"
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    REMEMBER_CHECKBOX = (By.ID, "remember")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")
    FORGOT_LINK = (By.LINK_TEXT, "Forgot Your Password?")
    REGISTER_LINK = (By.LINK_TEXT, "Register")

    def load(self):
        self.driver.get(self.URL)

    def login(self, email, password):
        self.enter_text(self.EMAIL_INPUT, email)
        self.enter_text(self.PASSWORD_INPUT, password)
        self.click_element(self.LOGIN_BUTTON)

    def get_browser_validation_msg(self):
        # Reads the physical popup message from Chrome
        el = self.wait_for_element(self.EMAIL_INPUT)
        return self.driver.execute_script("return arguments[0].validationMessage;", el)