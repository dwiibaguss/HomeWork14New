
from typing import Any, Literal

import pytest
from pages import home_page
from selenium.webdriver.common.keys import Keys
from config.settings import BASE_URL

from pages import input_page
from pages.home_page import HomePage
from pages.input_page import InputPage

from test_data.input_data import (
    TEXT_INPUT_DATA,
    EMAIL_INPUT_DATA,
    PASSWORD_INPUT_DATA
)



@pytest.mark.parametrize(
    "text_value, expected_result",
    [
        (TEXT_INPUT_DATA["valid"], "success"),
        (TEXT_INPUT_DATA["numeric"], "success"),
        (TEXT_INPUT_DATA["special_character"], "validation_error"),
        (TEXT_INPUT_DATA["empty"], "validation_error"),
    ],
    ids=[
        "valid_text",
        "numeric_text",
        "special_character_text",
        "empty_text"
    ]
)
# test_text_input
def test_text_input(browser: Any, text_value: str, expected_result: Literal['success'] | Literal['validation_error']):

    home_page = HomePage(browser)
    input_page = InputPage(browser)

    # NAVIGATION
    home_page.open(BASE_URL)
    input_page.open_input_menu()

    # INPUT
    input_page.enter_text(text_value)

    # HTML5 REQUIRED VALIDATION
    if expected_result == "success":
        assert input_page.is_text_input_required() is False

    # SUBMIT
    input_page.submit_text_input()

    # ASSERTION
    if expected_result == "success":

        actual_result = input_page.get_text_result()

        assert actual_result == text_value

    else:

        if text_value == "":
            assert input_page.is_text_input_required() is True
        else:
            assert input_page.is_text_error_displayed()



@pytest.mark.parametrize(
    "email_value, expected_result",
    [
        (EMAIL_INPUT_DATA["valid"], "success"),
        (EMAIL_INPUT_DATA["invalid"], "validation_error"),
        (EMAIL_INPUT_DATA["empty"], "validation_error"),
    ],
    ids=[
        "valid_email",
        "invalid_email",
        "empty_email",
    ]
)
#test email input
def test_email_input(browser: Any, email_value: str, expected_result: Literal['success'] | Literal['validation_error']):

    home_page = HomePage(browser)
    input_page = InputPage(browser)

    # NAVIGATION
    home_page.open(BASE_URL)
    input_page.open_input_menu()
    input_page.open_email_tab()

    # INPUT
    input_page.enter_email(email_value)

    # HTML5 REQUIRED VALIDATION
    if expected_result == "success":
        assert input_page.is_email_input_required() is False

    # SUBMIT
    input_page.submit_email_input()

    # ASSERTION
    if expected_result == "success":

        actual_result = input_page.get_text_result()

        assert actual_result == email_value

    else:

        if email_value == "":
            assert input_page.is_email_input_required() is True
        else:
            assert input_page.is_email_error_displayed()


@pytest.mark.parametrize(
    "password_value, expected_result",
    [
        (PASSWORD_INPUT_DATA["valid"], "success"),
        (PASSWORD_INPUT_DATA["invalid"], "validation_error"),
        (PASSWORD_INPUT_DATA["empty"], "validation_error"),
    ],
    ids=[
        "valid_password",
        "invalid_password",
        "empty_password",
    ]
)
#test password input
def test_password_input(browser: Any, password_value: str, expected_result: Literal['success'] | Literal['validation_error']):

    home_page = HomePage(browser)
    input_page = InputPage(browser)

    # NAVIGATION
    home_page.open(BASE_URL)
    input_page.open_input_menu()
    input_page.open_password_tab()

    # INPUT
    input_page.enter_password(password_value)

    # HTML5 REQUIRED VALIDATION
    if expected_result == "success":
        assert input_page.is_password_input_required() is False

        # SUBMIT
        input_page.submit_password_input()
    
        # ASSERTION
        if expected_result == "success":
    
            actual_result = input_page.get_text_result()
    
            assert actual_result == password_value
    
        else:
    
            if password_value == "":
                assert input_page.is_password_input_required() is True
            else:
                assert input_page.is_password_error_displayed()
