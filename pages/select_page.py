
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class SelectPage(BasePage):

    # ==========================================
    # MENU LOCATORS
    # ==========================================

    SELECT_INPUT_MENU = (
        By.LINK_TEXT,
        "Select input"
    )

    MULTIPLE_SELECT_MENU = (
        By.LINK_TEXT,
        "Multiple selects"
    )

    # ==========================================
    # COMMON LOCATORS
    # ==========================================

    SUBMIT_BUTTON = (
        By.ID,
        "submit-id-submit"
    )

    RESULT_TEXT = (
        By.ID,
        "result-text"
    )

    # ==========================================
    # CASE 1: SINGLE SELECT
    # ==========================================

    LANGUAGE_SELECT = (
        By.ID,
        "id_choose_language"
    )

    # ==========================================
    # CASE 2: MULTIPLE SELECTS
    # ==========================================

    DESTINATION_SELECT = (
        By.ID,
        "id_choose_the_place_you_want_to_go"
    )

    TRANSPORT_SELECT = (
        By.ID,
        "id_choose_how_you_want_to_get_there"
    )

    WHEN_SELECT = (
        By.ID,
        "id_choose_when_you_want_to_go"
    )

    # ==========================================
    # NAVIGATION
    # ==========================================

    def open_select_input_menu(self):
        self.click(self.SELECT_INPUT_MENU)

    def open_multiple_select_menu(self):
        self.click(self.MULTIPLE_SELECT_MENU)

    # ==========================================
    # CASE 1: SINGLE SELECT METHODS
    # ==========================================

    def select_language(self, language):
        element = self.find_element(self.LANGUAGE_SELECT)
        Select(element).select_by_visible_text(language)

    def submit_single_select(self):
        self.click(self.SUBMIT_BUTTON)

    def get_single_select_result(self):
        return self.get_text(self.RESULT_TEXT)

    def is_language_required(self):
        element = self.find_element(self.LANGUAGE_SELECT)

        return self.driver.execute_script(
            "return arguments[0].validity.valueMissing;",
            element
        )

    # ==========================================
    # CASE 2: MULTIPLE SELECT METHODS
    # ==========================================

    def select_destination(self, destination):
        element = self.find_element(self.DESTINATION_SELECT)
        Select(element).select_by_visible_text(destination)

    def select_transport(self, transport):
        element = self.find_element(self.TRANSPORT_SELECT)
        Select(element).select_by_visible_text(transport)

    def select_when(self, when):
        element = self.find_element(self.WHEN_SELECT)
        Select(element).select_by_visible_text(when)

    def submit_multiple_select(self):
        self.click(self.SUBMIT_BUTTON)

    def get_multiple_select_result(self):
        return self.get_text(self.RESULT_TEXT)

    # ==========================================
    # HTML5 REQUIRED VALIDATION
    # ==========================================

    def is_select_required(self, locator):
        element = self.find_element(locator)

        return self.driver.execute_script(
            "return arguments[0].validity.valueMissing;",
            element
        )

    def are_multiple_selects_required(self):
        return {
            "destination": self.is_select_required(
                self.DESTINATION_SELECT
            ),
            "transport": self.is_select_required(
                self.TRANSPORT_SELECT
            ),
            "when": self.is_select_required(
                self.WHEN_SELECT
            )
        }


    # ==========================================
    # NEGATIVE TEST VALIDATION
    # ==========================================

    def is_form_submission_blocked(self, locator):
        element = self.find_element(locator)

        return self.driver.execute_script(
            "return !arguments[0].validity.valid;",
            element
        )

    def get_selected_language(self):
        element = self.find_element(self.LANGUAGE_SELECT)
        return Select(element).first_selected_option.text

    def get_selected_destination(self):
        element = self.find_element(self.DESTINATION_SELECT)
        return Select(element).first_selected_option.text

    def get_selected_transport(self):
        element = self.find_element(self.TRANSPORT_SELECT)
        return Select(element).first_selected_option.text

    def get_selected_when(self):
        element = self.find_element(self.WHEN_SELECT)
        return Select(element).first_selected_option.text
