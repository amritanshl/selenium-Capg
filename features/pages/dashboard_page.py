from selenium.webdriver.common.by import By
from .base_page import BasePage

class DashboardPage(BasePage):
    URL = "https://acme-test.uipath.com/login"
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    REMEMBER_CHECKBOX = (By.ID, "remember")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")
    FORGOT_LINK = (By.LINK_TEXT, "Forgot Your Password?")
    REGISTER_LINK = (By.LINK_TEXT, "Register")
    WORKITEM  = (By.ID,"work-item")