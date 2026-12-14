
import pytest

from pages.home_page import HomePage
from pages.select_page import SelectPage

from config.settings import BASE_URL


@pytest.fixture
def single_select_setup(browser):
    home_page = HomePage(browser)
    select_page = SelectPage(browser)

    home_page.open(BASE_URL)
    select_page.open_select_input_menu()

    return select_page


# ==========================================
# CASE 1: SINGLE SELECT
# ==========================================

LANGUAGE_DATA = [
    "Python",
    "Ruby",
    "JavaScript",
    "Java",
    "C#",
]


@pytest.mark.parametrize(
    "language",
    LANGUAGE_DATA,
    ids=[
        "python",
        "ruby",
        "javascript",
        "java",
        "csharp"
    ]
)
def test_single_select_language(
    single_select_setup,
    language
):
    select_page = single_select_setup

    # Select language
    select_page.select_language(language)

    # Submit
    select_page.submit_single_select()

    # Verify result
    assert select_page.get_single_select_result() == language


# ==========================================
# NEGATIVE TEST: SINGLE SELECT
# ==========================================

def test_single_select_without_selection(single_select_setup):
    select_page = single_select_setup

    # Verify dropdown is empty and required
    assert select_page.is_language_required() is True

    # Submit without selecting language
    select_page.submit_single_select()

    # Verify result is not displayed
    assert select_page.is_element_displayed(
        select_page.RESULT_TEXT
    ) is False

    # Verify dropdown remains invalid
    assert select_page.is_language_required() is True


@pytest.fixture
def multiple_select_setup(browser):
    home_page = HomePage(browser)
    select_page = SelectPage(browser)

    home_page.open(BASE_URL)

    select_page.open_select_input_menu()
    select_page.open_multiple_select_menu()

    return select_page


def test_multiple_select_required(multiple_select_setup):
    select_page = multiple_select_setup

    # Verify all fields are required
    required_fields = select_page.are_multiple_selects_required()

    assert required_fields == {
        "destination": True,
        "transport": True,
        "when": True
    }

    # Select all fields
    select_page.select_destination("Sea")
    select_page.select_transport("Car")
    select_page.select_when("Today")

    # Verify all fields are no longer empty
    required_fields = select_page.are_multiple_selects_required()

    assert required_fields == {
        "destination": False,
        "transport": False,
        "when": False
    }


# ==========================================
# NEGATIVE TEST: MULTIPLE SELECTS
# ==========================================

NEGATIVE_MULTIPLE_SELECT_DATA = [
    (None, None, None),
    (None, "Car", "Today"),
    ("Sea", None, "Today"),
    ("Sea", "Car", None),
    (None, None, "Today"),
    (None, "Car", None),
    ("Sea", None, None),
]


@pytest.mark.parametrize(
    "destination, transport, when",
    NEGATIVE_MULTIPLE_SELECT_DATA,
    ids=[
        "all_fields_empty",
        "destination_empty",
        "transport_empty",
        "when_empty",
        "destination_transport_empty",
        "destination_when_empty",
        "transport_when_empty",
    ]
)
def test_multiple_select_with_empty_fields(
    multiple_select_setup,
    destination,
    transport,
    when
):
    select_page = multiple_select_setup

    # Select destination if provided
    if destination is not None:
        select_page.select_destination(destination)

    # Select transport if provided
    if transport is not None:
        select_page.select_transport(transport)

    # Select when if provided
    if when is not None:
        select_page.select_when(when)

    # Verify required validation
    assert select_page.is_select_required(
        select_page.DESTINATION_SELECT
    ) is (destination is None)

    assert select_page.is_select_required(
        select_page.TRANSPORT_SELECT
    ) is (transport is None)

    assert select_page.is_select_required(
        select_page.WHEN_SELECT
    ) is (when is None)

    # Submit
    select_page.submit_multiple_select()

    # Verify result is not displayed
    assert select_page.is_element_displayed(
        select_page.RESULT_TEXT
    ) is False
