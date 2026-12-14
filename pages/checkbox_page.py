
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckboxPage(BasePage):

    # =========================
    # NAVIGATION LOCATORS
    # =========================

    SINGLE_CHECKBOX_LINK = (
        By.XPATH,
        "//a[@href='/elements/checkbox/single_checkbox']"
    )

    MULT_CHECKBOX_LINK = (
        By.XPATH,
        "//a[@href='/elements/checkbox/mult_checkbox']"
    )

    # =========================
    # SINGLE CHECKBOX LOCATORS
    # =========================

    SINGLE_CHECKBOX = (
        By.ID,
        "id_checkbox_0"
    )

    SINGLE_CHECKBOX_LABEL = (
        By.CSS_SELECTOR,
        "label[for='id_checkbox_0']"
    )

    # =========================
    # MULTIPLE CHECKBOX LOCATORS
    # =========================

    CHECKBOX_ONE = (
        By.ID,
        "id_checkboxes_0"
    )

    CHECKBOX_TWO = (
        By.ID,
        "id_checkboxes_1"
    )

    CHECKBOX_THREE = (
        By.ID,
        "id_checkboxes_2"
    )

    CHECKBOX_ONE_LABEL = (
        By.CSS_SELECTOR,
        "label[for='id_checkboxes_0']"
    )

    CHECKBOX_TWO_LABEL = (
        By.CSS_SELECTOR,
        "label[for='id_checkboxes_1']"
    )

    CHECKBOX_THREE_LABEL = (
        By.CSS_SELECTOR,
        "label[for='id_checkboxes_2']"
    )

    # =========================
    # COMMON LOCATORS
    # =========================

    SUBMIT_BUTTON = (
        By.ID,
        "submit-id-submit"
    )

    RESULT_TEXT = (
        By.ID,
        "result-text"
    )

    # =========================
    # NAVIGATION METHODS
    # =========================

    def open_single_checkbox(self):
        self.click(self.SINGLE_CHECKBOX_LINK)

    def open_multiple_checkboxes(self):
        self.click(self.MULT_CHECKBOX_LINK)

    # =========================
    # SINGLE CHECKBOX METHODS
    # =========================

    def select_single_checkbox(self):
        checkbox = self.find_element(self.SINGLE_CHECKBOX)

        if not checkbox.is_selected():
            checkbox.click()

    def is_single_checkbox_selected(self):
        return self.find_element(
            self.SINGLE_CHECKBOX
        ).is_selected()

    def get_single_checkbox_label(self):
        return self.get_text(self.SINGLE_CHECKBOX_LABEL)

    # =========================
    # MULTIPLE CHECKBOX METHODS
    # =========================

    def select_checkbox_one(self):
        checkbox = self.find_element(self.CHECKBOX_ONE)

        if not checkbox.is_selected():
            checkbox.click()

    def select_checkbox_two(self):
        checkbox = self.find_element(self.CHECKBOX_TWO)

        if not checkbox.is_selected():
            checkbox.click()

    def select_checkbox_three(self):
        checkbox = self.find_element(self.CHECKBOX_THREE)

        if not checkbox.is_selected():
            checkbox.click()

    def get_checkbox_labels(self):
        return [
            self.get_text(self.CHECKBOX_ONE_LABEL),
            self.get_text(self.CHECKBOX_TWO_LABEL),
            self.get_text(self.CHECKBOX_THREE_LABEL)
        ]

    def get_checkbox_count(self):
        return len(
            self.driver.find_elements(
                By.CSS_SELECTOR,
                "input[type='checkbox']"
            )
        )

    # =========================
    # COMMON METHODS
    # =========================

    def submit_checkbox(self):
        self.click(self.SUBMIT_BUTTON)

    def is_submit_enabled(self):
        return self.find_element(
            self.SUBMIT_BUTTON
        ).is_enabled()

    def is_result_displayed(self):
        return self.is_visible(self.RESULT_TEXT)

    def get_result_text(self):
        return self.get_text(self.RESULT_TEXT)
