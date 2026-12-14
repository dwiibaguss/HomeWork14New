
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class TextareaPage(BasePage):

    # MENU LOCATORS
    SINGLE_TEXTAREA_MENU = (
        By.XPATH,
        "//a[@href='/elements/textarea/single']"
    )

    MULTIPLE_TEXTAREA_MENU = (
        By.XPATH,
        "//a[@href='/elements/textarea/textareas']"
    )

    # SINGLE TEXTAREA LOCATORS
    TEXTAREA_INPUT = (By.ID, "id_text_area")

    # MULTIPLE TEXTAREA LOCATORS
    FIRST_CHAPTER = (By.ID, "id_first_chapter")
    SECOND_CHAPTER = (By.ID, "id_second_chapter")
    THIRD_CHAPTER = (By.ID, "id_third_chapter")

    # SUBMIT LOCATOR
    SUBMIT_BUTTON = (By.ID, "submit-id-submit")

    # RESULT LOCATOR
    RESULT_TEXT = (By.ID, "result-text")

    # NAVIGATION
    def open_single_textarea_menu(self):
        self.click(self.SINGLE_TEXTAREA_MENU)

    def open_multiple_textareas_menu(self):
        self.click(self.MULTIPLE_TEXTAREA_MENU)

    # SINGLE TEXTAREA ACTIONS
    def enter_textarea(self, text):
        self.enter_text_value(self.TEXTAREA_INPUT, text)

    def submit_single_textarea(self):
        self.click(self.SUBMIT_BUTTON)

    def is_single_textarea_required(self):
        element = self.find_element(self.TEXTAREA_INPUT)

        return self.driver.execute_script(
            "return arguments[0].validity.valueMissing;",
            element
        )

    # MULTIPLE TEXTAREA ACTIONS
    def enter_first_chapter(self, text):
        self.enter_text_value(self.FIRST_CHAPTER, text)

    def enter_second_chapter(self, text):
        self.enter_text_value(self.SECOND_CHAPTER, text)

    def enter_third_chapter(self, text):
        self.enter_text_value(self.THIRD_CHAPTER, text)

    def submit_multiple_textareas(self):
        self.click(self.SUBMIT_BUTTON)

    def is_first_chapter_required(self):
        element = self.find_element(self.FIRST_CHAPTER)

        return self.driver.execute_script(
            "return arguments[0].validity.valueMissing;",
            element
        )

    # RESULT VALIDATION
    def is_result_displayed(self):
        return self.is_element_displayed(self.RESULT_TEXT)

    def get_result_text(self):
        element = self.find_element(self.RESULT_TEXT)

        return self.driver.execute_script("""
        const element = arguments[0].cloneNode(true);

        element.querySelectorAll('br').forEach(br => {
            br.replaceWith('\\n');
        });

        return element.textContent;
    """, element)