
import pytest

from config.settings import BASE_URL
from pages.home_page import HomePage
from pages.textarea_page import TextareaPage


# ==========================================
# FIXTURE
# ==========================================

@pytest.fixture
def single_textarea_setup(browser):

    home_page = HomePage(browser)
    textarea_page = TextareaPage(browser)

    home_page.open(BASE_URL)
    textarea_page.open_single_textarea_menu()

    return textarea_page


@pytest.fixture
def multiple_textareas_setup(browser):

    home_page = HomePage(browser)
    textarea_page = TextareaPage(browser)

    home_page.open(BASE_URL)

    # Masuk ke halaman Textarea terlebih dahulu
    textarea_page.open_single_textarea_menu()

    # Kemudian klik tab Multiple Textareas
    textarea_page.open_multiple_textareas_menu()

    return textarea_page


# ==========================================
# CASE 1: SINGLE TEXTAREA
# ==========================================

@pytest.mark.parametrize(
    "text_value",
    [
        "This is my first textarea test",
        "Testing textarea with multiple lines\nLine two\nLine three",
        "1234567890",
        "!@#$%^&*()",
    ],
    ids=[
        "normal_text",
        "multiple_lines",
        "numeric_text",
        "special_character"
    ]
)
def test_single_textarea(single_textarea_setup, text_value):

    textarea_page = single_textarea_setup

    print([
    method for method in dir(textarea_page)
    if not method.startswith("_")
    and callable(getattr(textarea_page, method))
    ])

    textarea_page.enter_textarea(text_value)
    textarea_page.submit_single_textarea()

    assert textarea_page.is_result_displayed() is True

    result = textarea_page.get_result_text()

    assert result == text_value


def test_single_textarea_required(single_textarea_setup):

    textarea_page = single_textarea_setup

    assert textarea_page.is_single_textarea_required() is True


# ==========================================
# CASE 2: MULTIPLE TEXTAREAS
# ==========================================

def test_multiple_textareas(multiple_textareas_setup):

    textarea_page = multiple_textareas_setup

    first_text = "First chapter content"
    second_text = "Second chapter content"
    third_text = "Third chapter content"

    textarea_page.enter_first_chapter(first_text)
    textarea_page.enter_second_chapter(second_text)
    textarea_page.enter_third_chapter(third_text)

    textarea_page.submit_multiple_textareas()

    assert textarea_page.is_result_displayed() is True

    expected_result = (
        f"{first_text}\n"
        f"{second_text}\n"
        f"{third_text}"
    )

    result = textarea_page.get_result_text()

    assert result == expected_result


def test_multiple_textareas_first_chapter_required(
    multiple_textareas_setup
):

    textarea_page = multiple_textareas_setup

    assert textarea_page.is_first_chapter_required() is True
