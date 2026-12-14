"""Step definitions untuk halaman Checkbox."""

from behave import given, then, when

from config.settings import BASE_URL
from pages.checkbox_page import CheckboxPage
from pages.home_page import HomePage

# Nama pilihan di file .feature -> method POM untuk mencentangnya
CHECKBOX_METHODS = {
    "one": "select_checkbox_one",
    "two": "select_checkbox_two",
    "three": "select_checkbox_three",
}


# ==========================================
# GIVEN - NAVIGASI
# ==========================================

@given("saya membuka halaman Single checkbox")
def step_open_single_checkbox(context):
    HomePage(context.driver).open(BASE_URL)
    context.checkbox_page = CheckboxPage(context.driver)
    context.checkbox_page.open_single_checkbox()
    context.submit = context.checkbox_page.submit_checkbox


@given("saya membuka halaman Multiple checkboxes")
def step_open_multiple_checkboxes(context):
    step_open_single_checkbox(context)
    context.checkbox_page.open_multiple_checkboxes()


# ==========================================
# WHEN - AKSI
# ==========================================

@when("saya mencentang checkbox tunggal")
def step_check_single(context):
    context.checkbox_page.select_single_checkbox()


@when('saya mencentang checkbox "{choices}"')
def step_check_multiple(context, choices):
    for choice in [c.strip().lower() for c in choices.split(",")]:
        assert choice in CHECKBOX_METHODS, f"Pilihan checkbox '{choice}' tidak dikenal"
        getattr(context.checkbox_page, CHECKBOX_METHODS[choice])()


# ==========================================
# THEN - VALIDASI
# ==========================================

@then('label checkbox adalah "{label}"')
def step_checkbox_label(context, label):
    actual = context.checkbox_page.get_single_checkbox_label()
    assert actual == label, f"Label '{actual}' tidak sama dengan '{label}'"


@then("checkbox tunggal dalam keadaan tercentang")
def step_single_checked(context):
    assert context.checkbox_page.is_single_checkbox_selected() is True


@then("checkbox tunggal tidak tercentang")
def step_single_unchecked(context):
    assert context.checkbox_page.is_single_checkbox_selected() is False


@then("tombol Submit checkbox aktif")
def step_checkbox_submit_enabled(context):
    assert context.checkbox_page.is_submit_enabled() is True


@then('hasil checkbox memuat "{text}"')
def step_checkbox_result_contains(context, text):
    page = context.checkbox_page
    assert page.is_result_displayed() is True, "Hasil checkbox tidak tampil"
    actual = page.get_result_text()
    assert text.lower() in actual.lower(), f"Hasil '{actual}' tidak memuat '{text}'"


@then('hasil checkbox adalah "{expected}"')
def step_checkbox_result_equals(context, expected):
    page = context.checkbox_page
    assert page.is_result_displayed() is True, "Hasil checkbox tidak tampil"
    actual = page.get_result_text()
    assert actual == expected, f"Hasil '{actual}' tidak sama dengan '{expected}'"


@then("hasil checkbox tidak tampil")
def step_checkbox_result_not_displayed(context):
    page = context.checkbox_page
    assert page.is_element_displayed(page.RESULT_TEXT) is False, (
        "Hasil tampil padahal tidak ada checkbox yang dicentang"
    )
