"""Step definitions untuk halaman Select input."""

from behave import given, then, when

from config.settings import BASE_URL
from pages.home_page import HomePage
from pages.select_page import SelectPage

# Tanda "-" di tabel Examples berarti dropdown dibiarkan kosong
EMPTY = "-"


# ==========================================
# GIVEN - NAVIGASI
# ==========================================

@given("saya membuka halaman Select input")
def step_open_select_input(context):
    HomePage(context.driver).open(BASE_URL)
    context.select_page = SelectPage(context.driver)
    context.select_page.open_select_input_menu()
    context.submit = context.select_page.submit_single_select


@given("saya membuka halaman Multiple selects")
def step_open_multiple_selects(context):
    step_open_select_input(context)
    context.select_page.open_multiple_select_menu()
    context.submit = context.select_page.submit_multiple_select


# ==========================================
# WHEN - AKSI
# ==========================================

@when('saya memilih bahasa "{language}"')
def step_select_language(context, language):
    context.select_page.select_language(language)


@when('saya memilih tujuan "{destination}", transportasi "{transport}", dan waktu "{when_value}"')
def step_select_trip(context, destination, transport, when_value):
    page = context.select_page
    context.trip = {
        "destination": destination,
        "transport": transport,
        "when": when_value,
    }

    if destination != EMPTY:
        page.select_destination(destination)
    if transport != EMPTY:
        page.select_transport(transport)
    if when_value != EMPTY:
        page.select_when(when_value)


# ==========================================
# THEN - VALIDASI
# ==========================================

@then('hasil select adalah "{expected}"')
def step_select_result(context, expected):
    actual = context.select_page.get_single_select_result()
    assert actual == expected, f"Hasil '{actual}' tidak sama dengan '{expected}'"


@then("hasil select tidak tampil")
def step_select_result_not_displayed(context):
    page = context.select_page
    assert page.is_element_displayed(page.RESULT_TEXT) is False, (
        "Hasil tampil padahal dropdown wajib belum dipilih"
    )


@then("dropdown bahasa ditandai wajib diisi")
def step_language_required(context):
    assert context.select_page.is_language_required() is True


@then("semua dropdown perjalanan ditandai wajib diisi")
def step_all_trip_required(context):
    actual = context.select_page.are_multiple_selects_required()
    assert actual == {"destination": True, "transport": True, "when": True}, actual


@then("tidak ada dropdown perjalanan yang ditandai wajib diisi")
def step_no_trip_required(context):
    actual = context.select_page.are_multiple_selects_required()
    assert actual == {"destination": False, "transport": False, "when": False}, actual


@then("hanya dropdown perjalanan yang kosong ditandai wajib diisi")
def step_only_empty_trip_required(context):
    actual = context.select_page.are_multiple_selects_required()
    expected = {key: value == EMPTY for key, value in context.trip.items()}
    assert actual == expected, f"Status wajib diisi {actual}, seharusnya {expected}"
