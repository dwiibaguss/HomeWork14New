from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from pages.base_page import BasePage


class InputPage(BasePage):

    # =========================
    # NAVIGATION LOCATORS
    # =========================

    TEXT_INPUT_MENU = (By.LINK_TEXT, "Text input")
    EMAIL_MENU = (By.LINK_TEXT, "Email field")
    PASSWORD_MENU = (By.LINK_TEXT, "Password field")

    # =========================
    # INPUT LOCATORS
    # =========================

    TEXT_INPUT = (By.ID, "id_text_string")
    TEXT_RESULT = (By.ID, "result-text")
    EMAIL_INPUT = (By.ID, "id_email")
    PASSWORD_INPUT = (By.ID, "id_password")

    # VALIDATION ERROR LOCATORS
    TEXT_ERROR = (By.ID, "error_1_id_text_string")
    EMAIL_ERROR = (By.ID, "error_1_id_email")
    PASSWORD_ERROR = (By.ID, "error_1_id_password") 

    # =========================
    # NAVIGATION METHODS
    # =========================

    def open_input_menu(self):
        self.click(self.TEXT_INPUT_MENU)

    def open_email_tab(self):
        self.click(self.EMAIL_MENU)

    def open_password_tab(self):
        self.click(self.PASSWORD_MENU)

    # =========================
    # INPUT METHODS
    # =========================

    def enter_text(self, text):
        self.enter_text_value(self.TEXT_INPUT, text)

    def submit_text_input(self):
        element = self.find_element(self.TEXT_INPUT)
        element.send_keys(Keys.ENTER)

    def get_text_result(self):
        return self.get_text(self.TEXT_RESULT)

    def enter_email(self, email):
        self.enter_text_value(self.EMAIL_INPUT, email)

    def submit_email_input(self):
            element = self.find_element(self.EMAIL_INPUT)
            element.send_keys(Keys.ENTER)

    def enter_password(self, password):
        self.enter_text_value(self.PASSWORD_INPUT, password)

    def submit_password_input(self):
            element = self.find_element(self.PASSWORD_INPUT)
            element.send_keys(Keys.ENTER)

    # VALIDATION METHODS
    def is_text_error_displayed(self):
        return self.is_element_displayed(self.TEXT_ERROR)

    def is_email_error_displayed(self):
        return self.is_element_displayed(self.EMAIL_ERROR)

    def is_password_error_displayed(self):
        return self.is_element_displayed(self.PASSWORD_ERROR)

    
    # =========================
    # HTML5 REQUIRED VALIDATION
    # =========================

    def is_required(self, locator):
        element = self.find_element(locator)

        return self.driver.execute_script(
            "return arguments[0].validity.valueMissing;",
            element
        )

    def is_text_input_required(self):
        return self.is_required(self.TEXT_INPUT)

    def is_email_input_required(self):
        return self.is_required(self.EMAIL_INPUT)

    def is_password_input_required(self):
        return self.is_required(self.PASSWORD_INPUT)


   
    