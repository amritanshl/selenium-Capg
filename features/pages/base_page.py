# Correct way to import WebDriverWait and expected_conditions
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 15

    def wait_for_page_load(self):
        """Wait until the document readyState is complete."""
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )

    def wait_for_element(self, locator):
        """Wait for an element to be visible and return it."""
        return WebDriverWait(self.driver, self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def click_element(self, locator):
        """Wait for element to be clickable and click it."""
        element = WebDriverWait(self.driver, self.timeout).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def enter_text(self, locator, text):
        """Clear the input box and insert text."""
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)

    def select_dropdown_by_visible_text(self, locator, text):
        """Select an option from a standard HTML select dropdown."""
        element = self.wait_for_element(locator)
        select = select(element)
        select.select_by_visible_text(text)

    def check_checkbox(self, locator):
        """Check a checkbox if it is not already checked."""
        element = self.wait_for_element(locator)
        if not element.is_selected():
            element.click()
            
    def get_page_title(self):
        """Return the current page title."""
        return self.driver.title
        
    def get_current_url(self):
        """Return the current URL."""
        return self.driver.current_url