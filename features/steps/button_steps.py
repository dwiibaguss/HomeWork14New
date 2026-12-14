"""Step definitions untuk halaman Buttons."""

from behave import given, then, when

from config.settings import BASE_URL
from pages.button_page import ButtonPage
from pages.home_page import HomePage


# ==========================================
# GIVEN - NAVIGASI
# ==========================================

@given("saya membuka halaman Simple button")
def step_open_simple_button(context):
    HomePage(context.driver).open(BASE_URL)
    context.button_page = ButtonPage(context.driver)
    context.button_page.open_simple_button()
    context.submit = context.button_page.submit_basic_click


@given("saya membuka tab Looks like a button")
def step_open_like_a_button(context):
    context.button_page.open_like_a_button()


@given("saya membuka tab Disabled")
def step_open_disabled(context):
    context.button_page.open_disabled_button()
    context.submit = context.button_page.submit_disabled_button


# ==========================================
# WHEN - AKSI
# ==========================================

@when("saya menekan link yang terlihat seperti tombol")
def step_click_like_button(context):
    context.button_page.click_like_button()


@when('saya mengubah status tombol menjadi "{state}"')
def step_select_state(context, state):
    context.button_page.select_button_state(state)


# ==========================================
# THEN - VALIDASI
# ==========================================

@then("hasil klik tombol tampil")
def step_button_result_displayed(context):
    result = context.button_page.get_result_text()
    assert result != "", "Hasil klik tombol kosong"


@then("hasil klik tombol tidak tampil")
def step_button_result_not_displayed(context):
    page = context.button_page
    assert page.is_element_displayed(page.RESULT_TEXT) is False, (
        "Hasil tampil padahal tombol belum/tidak bisa diklik"
    )


@then("tombol Submit dalam keadaan nonaktif")
def step_submit_disabled(context):
    assert context.button_page.is_submit_button_enabled() is False, (
        "Tombol Submit seharusnya nonaktif"
    )


@then("tombol Submit dalam keadaan aktif")
def step_submit_enabled(context):
    assert context.button_page.is_submit_button_enabled() is True, (
        "Tombol Submit seharusnya aktif"
    )
