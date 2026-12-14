"""Step yang dipakai bersama oleh beberapa fitur."""

from behave import given, then, when
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import BASE_URL, EXPLICIT_WAIT
from pages.home_page import HomePage


@given("saya membuka website QA Practice")
def step_open_website(context):
    HomePage(context.driver).open(BASE_URL)
    WebDriverWait(context.driver, EXPLICIT_WAIT).until(
        lambda driver: driver.execute_script("return document.readyState") == "complete"
    )


@then('URL halaman mengandung "{text}"')
def step_url_contains(context, text):
    assert text in context.driver.current_url, (
        f"URL '{context.driver.current_url}' tidak mengandung '{text}'"
    )


@then("judul halaman tidak kosong")
def step_title_not_empty(context):
    assert context.driver.title.strip() != "", "Judul halaman kosong"


@when("saya menekan tombol Submit")
def step_click_submit(context):
    """
    Tombol Submit dipakai di halaman Button, Checkbox, Select, dan Textarea.
    Step 'Given saya membuka halaman ...' menyimpan aksi submit milik page object
    yang sedang aktif ke context.submit, jadi step ini tetap memakai method POM.
    """
    assert hasattr(context, "submit"), (
        "Belum ada halaman yang dibuka. Tambahkan step 'Given saya membuka halaman ...'"
    )
    context.submit()
