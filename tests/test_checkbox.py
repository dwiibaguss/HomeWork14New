
from unittest import result

import pytest

from config.settings import BASE_URL
from pages.home_page import HomePage
from pages.checkbox_page import CheckboxPage


@pytest.fixture
def checkbox_setup(browser):
    home_page = HomePage(browser)
    checkbox_page = CheckboxPage(browser)

    home_page.open(BASE_URL)
    checkbox_page.open_single_checkbox()

    return checkbox_page


def test_single_checkbox(checkbox_setup):
    checkbox_page = checkbox_setup

    # Verify checkbox label
    assert checkbox_page.get_single_checkbox_label() == "Select me or not"

    # Verify checkbox can be selected
    checkbox_page.select_single_checkbox()
    assert checkbox_page.is_single_checkbox_selected() is True

    # Verify submit button always enabled
    assert checkbox_page.is_submit_enabled() is True

    # Submit checkbox
    checkbox_page.submit_checkbox()

    # Verify selected checkbox result
    assert checkbox_page.is_result_displayed() is True
    assert "Select me or not".lower() in checkbox_page.get_result_text().lower()


def test_single_checkbox_without_selection(checkbox_setup):
    checkbox_page = checkbox_setup

    # Verify checkbox is not selected
    assert checkbox_page.is_single_checkbox_selected() is False

    # Verify submit button always enabled
    assert checkbox_page.is_submit_enabled() is True

    # Submit without selection
    checkbox_page.submit_checkbox()

    # Verify result is not displayed
    assert checkbox_page.is_result_displayed() is False


@pytest.fixture
def multiple_checkbox_setup(browser):
    home_page = HomePage(browser)
    checkbox_page = CheckboxPage(browser)

    home_page.open(BASE_URL)
    checkbox_page.open_single_checkbox()
    checkbox_page.open_multiple_checkboxes()

    return checkbox_page


@pytest.mark.parametrize(
    "checkbox_methods, expected_result",
    [
        (["select_checkbox_one"], "one"),
        (["select_checkbox_two"], "two"),
        (["select_checkbox_three"], "three"),
        (["select_checkbox_one", "select_checkbox_two"], "one, two"),
        (["select_checkbox_one", "select_checkbox_three"], "one, three"),
        (["select_checkbox_two", "select_checkbox_three"], "two, three"),
        (
            [
                "select_checkbox_one",
                "select_checkbox_two",
                "select_checkbox_three"
            ],
            "one, two, three"
        ),
    ]
)
def test_multiple_checkbox_combinations(
    multiple_checkbox_setup,
    checkbox_methods,
    expected_result
):
    checkbox_page = multiple_checkbox_setup

    # Select checkbox based on parameter
    for method in checkbox_methods:
        getattr(checkbox_page, method)()

    # Submit
    checkbox_page.submit_checkbox()

    # Verify result
    assert checkbox_page.is_result_displayed() is True

    assert checkbox_page.get_result_text() == expected_result


def test_multiple_checkboxes_without_selection(multiple_checkbox_setup):
    checkbox_page = multiple_checkbox_setup

    # Submit without selecting any checkbox
    checkbox_page.submit_checkbox()

    # Verify result is not displayed
    assert checkbox_page.is_result_displayed() is False

