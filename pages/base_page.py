import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

from config.settings import EXPLICIT_WAIT, ACTION_DELAY


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)

    def find_element(self, locator):
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )

    def click(self, locator):
        element = self.wait.until(
        EC.element_to_be_clickable(locator)
    )
        self.driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        element
    )
        time.sleep(ACTION_DELAY)
        element.click()

    def enter_text_value(self, locator, text):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        time.sleep(ACTION_DELAY)
        element.clear()
        element.send_keys(text)

    def clear(self, locator):
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        element.clear()

    def get_text(self, locator):
        return self.find_element(locator).text

    def get_attribute(self, locator, attribute):
        return self.find_element(locator).get_attribute(attribute)

    def get_value(self, locator):
        return self.get_attribute(locator, "value")

    def is_visible(self, locator):
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(locator)
            )
            return element.is_displayed()

        except TimeoutException:
            return False

    def is_element_displayed(self, locator):
        elements = self.driver.find_elements(*locator)

        return any(
        element.is_displayed()
        for element in elements
    )
    
