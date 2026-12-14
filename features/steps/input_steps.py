"""Step definitions untuk halaman Inputs: Text input, Email field, Password field."""

from behave import given, then, when
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import BASE_URL, EXPLICIT_WAIT
from pages.home_page import HomePage
from pages.input_page import InputPage

MAX_TEXT_LENGTH = 25

# Konfigurasi per jenis kolom: locator kolom, locator pesan error,
# nama method POM untuk isi / submit / cek required.
FIELDS = {
    "teks": {
        "locator": InputPage.TEXT_INPUT,
        "error": InputPage.TEXT_ERROR,
        "enter": "enter_text",
        "submit": "submit_text_input",
        "required": "is_text_input_required",
    },
    "email": {
        "locator": InputPage.EMAIL_INPUT,
        "error": InputPage.EMAIL_ERROR,
        "enter": "enter_email",
        "submit": "submit_email_input",
        "required": "is_email_input_required",
    },
    "password": {
        "locator": InputPage.PASSWORD_INPUT,
        "error": InputPage.PASSWORD_ERROR,
        "enter": "enter_password",
        "submit": "submit_password_input",
        "required": "is_password_input_required",
    },
}


# ==========================================
# HELPER
# ==========================================

def _wait_for_outcome(context, field):
    """
    Tunggu sampai form memberi reaksi setelah Enter ditekan, lalu kembalikan:
      "result"  -> hasil tampil (input diterima)
      "error"   -> pesan error validasi dari server tampil
      "invalid" -> browser menolak lewat validasi HTML5 (form tidak terkirim)
      None      -> tidak ada reaksi sampai batas waktu
    """
    page = context.input_page
    config = FIELDS[field]

    def outcome(driver):
        if page.is_element_displayed(page.TEXT_RESULT):
            return "result"
        if page.is_element_displayed(config["error"]):
            return "error"
        elements = driver.find_elements(*config["locator"])
        if elements and driver.execute_script(
            "return !arguments[0].validity.valid;", elements[0]
        ):
            return "invalid"
        return False

    try:
        return WebDriverWait(
            context.driver,
            EXPLICIT_WAIT,
            ignored_exceptions=[StaleElementReferenceException],
        ).until(outcome)
    except TimeoutException:
        return None


def _assert_accepted(context):
    actual = context.input_page.get_text_result()
    assert actual == context.input_value, (
        f"Hasil '{actual}' tidak sama dengan input '{context.input_value}'"
    )


def _assert_rejected(context, field):
    outcome = _wait_for_outcome(context, field)
    if outcome == "result":
        actual = context.input_page.get_text_result()
        raise AssertionError(
            f"Input '{context.input_value}' seharusnya ditolak, "
            f"tetapi diterima dengan hasil '{actual}'"
        )
    assert outcome in ("error", "invalid"), (
        f"Input '{context.input_value}' tidak memunculkan validasi apa pun"
    )


def _open_input_page(context):
    HomePage(context.driver).open(BASE_URL)
    context.input_page = InputPage(context.driver)
    context.input_page.open_input_menu()


# ==========================================
# GIVEN - NAVIGASI
# ==========================================

@given("saya membuka halaman Text input")
def step_open_text_input(context):
    _open_input_page(context)


@given("saya membuka halaman Email field")
def step_open_email_field(context):
    _open_input_page(context)
    context.input_page.open_email_tab()


@given("saya membuka halaman Password field")
def step_open_password_field(context):
    _open_input_page(context)
    context.input_page.open_password_tab()


# ==========================================
# WHEN - ISI & SUBMIT
# ==========================================

@when('saya memasukkan {field:w} "{value}"')
def step_enter_value(context, field, value):
    assert field in FIELDS, f"Jenis kolom '{field}' tidak dikenal"
    context.input_value = value
    getattr(context.input_page, FIELDS[field]["enter"])(value)


@when("saya mengosongkan kolom {field:w}")
def step_clear_field(context, field):
    context.input_value = ""
    getattr(context.input_page, FIELDS[field]["enter"])("")


@when("saya memasukkan teks sepanjang {length:d} karakter")
def step_enter_text_with_length(context, length):
    # Hanya karakter yang diizinkan (huruf & angka), supaya yang diuji murni panjangnya
    pattern = "abcdefghij0123456789"
    context.input_value = (pattern * (length // len(pattern) + 1))[:length]
    context.input_page.enter_text(context.input_value)


@when("saya menekan Enter pada kolom {field:w}")
def step_press_enter(context, field):
    getattr(context.input_page, FIELDS[field]["submit"])()


# ==========================================
# THEN - VALIDASI
# ==========================================

@then("input {field:w} diterima")
def step_input_accepted(context, field):
    _assert_accepted(context)


@then("input {field:w} ditolak")
def step_input_rejected(context, field):
    _assert_rejected(context, field)


@then("kolom {field:w} ditandai wajib diisi")
def step_field_required(context, field):
    is_required = getattr(context.input_page, FIELDS[field]["required"])()
    assert is_required is True, f"Kolom {field} tidak ditandai wajib diisi"


@then("hasil teks tidak tampil")
def step_text_result_not_displayed(context):
    page = context.input_page
    assert page.is_element_displayed(page.TEXT_RESULT) is False, (
        "Hasil tampil padahal input seharusnya tidak terkirim"
    )


@then("kolom teks tidak menerima lebih dari 25 karakter")
def step_text_max_length(context):
    """
    Lolos jika teks yang terlalu panjang ditolak (error / validasi HTML5),
    ATAU dipotong browser sehingga yang terkirim maksimal 25 karakter.
    Gagal hanya jika teks lebih dari 25 karakter diterima utuh.
    """
    outcome = _wait_for_outcome(context, "teks")

    if outcome == "result":
        actual = context.input_page.get_text_result()
        assert len(actual) <= MAX_TEXT_LENGTH, (
            f"Teks {len(actual)} karakter diterima, batas maksimal {MAX_TEXT_LENGTH}"
        )
        assert actual != context.input_value, (
            "Teks yang lebih dari batas diterima utuh"
        )
    else:
        assert outcome in ("error", "invalid"), (
            "Tidak ada reaksi apa pun setelah teks terlalu panjang dikirim"
        )
