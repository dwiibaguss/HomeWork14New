
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class ButtonPage(BasePage):

    # NAVIGATION LOCATORS
    SIMPLE_BUTTON = (By.LINK_TEXT, "Simple button")
    LIKE_A_BUTTON = (By.LINK_TEXT, "Looks like a button")
    DISABLED_BUTTON = (By.LINK_TEXT, "Disabled")

    # BASIC CLICK LOCATORS
    SUBMIT_BUTTON = (By.ID, "submit-id-submit")
    RESULT_TEXT = (By.ID, "result-text")

    # LOOKS LIKE A BUTTON LOCATOR
    LIKE_BUTTON = (
        By.CSS_SELECTOR,
        "a.a-button[onclick*='button-form']"
    )

    # DISABLED BUTTON LOCATORS
    SELECT_STATE = (By.ID, "id_select_state")

    def open_simple_button(self):
        self.find_element(self.SIMPLE_BUTTON).click()

    # CASE 1 - BASIC CLICK
    def submit_basic_click(self):
        self.find_element(self.SUBMIT_BUTTON).click()

    # CASE 2 - LOOKS LIKE A BUTTON
    def open_like_a_button(self):
        self.find_element(self.LIKE_A_BUTTON).click()

    def click_like_button(self):
        self.find_element(self.LIKE_BUTTON).click()

    # CASE 3 - DISABLED BUTTON
    def open_disabled_button(self):
        self.find_element(self.DISABLED_BUTTON).click()

    def select_button_state(self, state):
        element = self.find_element(self.SELECT_STATE)
        Select(element).select_by_value(state)

    def is_submit_button_enabled(self):
        return self.find_element(
            self.SUBMIT_BUTTON
        ).is_enabled()

    def submit_disabled_button(self):
        self.find_element(self.SUBMIT_BUTTON).click()

    # RESULT
    def get_result_text(self):
        element = WebDriverWait(
            self.driver, 10
        ).until(
            EC.visibility_of_element_located(self.RESULT_TEXT)
        )
        return element.text

def is_result_displayed(self):
    return self.is_element_displayed(self.RESULT_TEXT)