
from pages.home_page import HomePage
from pages.button_page import ButtonPage
from config.settings import BASE_URL


# CASE 1 - BASIC CLICK
def test_basic_click(browser):

    home_page = HomePage(browser)
    button_page = ButtonPage(browser)

    home_page.open(BASE_URL)
    button_page.open_simple_button()

    button_page.submit_basic_click()

    result = button_page.get_result_text()

    assert result != ""

#Basic Click – tanpa klik button
def test_basic_click_without_submit(browser):

    home_page = HomePage(browser)
    button_page = ButtonPage(browser)

    home_page.open(BASE_URL)
    button_page.open_simple_button()

    assert button_page.is_element_displayed(
        button_page.RESULT_TEXT
    ) is False


# CASE 2 - LOOKS LIKE A BUTTON
def test_looks_like_a_button(browser):

    home_page = HomePage(browser)
    button_page = ButtonPage(browser)

    home_page.open(BASE_URL)
    button_page.open_simple_button()
    button_page.open_like_a_button()

    button_page.click_like_button()

    result = button_page.get_result_text()

    assert result != ""

#Looks Like a Button – tanpa klik link
def test_like_button_without_click(browser):

    home_page = HomePage(browser)
    button_page = ButtonPage(browser)

    home_page.open(BASE_URL)
    button_page.open_simple_button()
    button_page.open_like_a_button()

    assert button_page.is_element_displayed(
    button_page.RESULT_TEXT
) is False

# CASE 3 - DISABLED BUTTON
def test_disabled_button(browser):

    home_page = HomePage(browser)
    button_page = ButtonPage(browser)

    home_page.open(BASE_URL)
    button_page.open_simple_button()
    button_page.open_disabled_button()

    # Initially button should be disabled
    assert button_page.is_submit_button_enabled() is False

    # Change dropdown to Enabled
    button_page.select_button_state("enabled")

    # Verify button is enabled
    assert button_page.is_submit_button_enabled() is True

    # Submit
    button_page.submit_disabled_button()

    result = button_page.get_result_text()

    assert result != ""

#Disabled – button tidak boleh diklik
def test_disabled_button_cannot_be_clicked(browser):

    home_page = HomePage(browser)
    button_page = ButtonPage(browser)

    home_page.open(BASE_URL)
    button_page.open_simple_button()
    button_page.open_disabled_button()

    assert button_page.is_submit_button_enabled() is False

    assert button_page.is_element_displayed(
    button_page.RESULT_TEXT
) is False

#Disabled – kembali ke kondisi Disabled
def test_button_disabled_again(browser):

    home_page = HomePage(browser)
    button_page = ButtonPage(browser)

    home_page.open(BASE_URL)
    button_page.open_simple_button()
    button_page.open_disabled_button()

    button_page.select_button_state("enabled")

    assert button_page.is_submit_button_enabled() is True

    button_page.select_button_state("disabled")

    assert button_page.is_submit_button_enabled() is False   