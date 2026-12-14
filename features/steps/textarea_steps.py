"""Step definitions untuk halaman Text area."""

from behave import given, then, when

from config.settings import BASE_URL
from pages.home_page import HomePage
from pages.textarea_page import TextareaPage


# ==========================================
# GIVEN - NAVIGASI
# ==========================================

@given("saya membuka halaman Single textarea")
def step_open_single_textarea(context):
    HomePage(context.driver).open(BASE_URL)
    context.textarea_page = TextareaPage(context.driver)
    context.textarea_page.open_single_textarea_menu()
    context.submit = context.textarea_page.submit_single_textarea


@given("saya membuka halaman Multiple textareas")
def step_open_multiple_textareas(context):
    step_open_single_textarea(context)
    context.textarea_page.open_multiple_textareas_menu()
    context.submit = context.textarea_page.submit_multiple_textareas
    context.chapters = {}


# ==========================================
# WHEN - AKSI
# ==========================================

@when("saya mengisi textarea dengan teks berikut:")
def step_fill_textarea_docstring(context):
    # context.text berisi teks di antara tanda """ pada file .feature
    context.textarea_value = context.text
    context.textarea_page.enter_textarea(context.text)


@when('saya mengisi textarea dengan "{text}"')
def step_fill_textarea(context, text):
    context.textarea_value = text
    context.textarea_page.enter_textarea(text)


@when('saya mengisi chapter {number:d} dengan "{text}"')
def step_fill_chapter(context, number, text):
    actions = {
        1: context.textarea_page.enter_first_chapter,
        2: context.textarea_page.enter_second_chapter,
        3: context.textarea_page.enter_third_chapter,
    }
    assert number in actions, f"Chapter {number} tidak ada (hanya 1-3)"
    actions[number](text)
    context.chapters[number] = text


# ==========================================
# THEN - VALIDASI
# ==========================================

@then("hasil textarea sama dengan teks yang dimasukkan")
def step_textarea_result_equals(context):
    page = context.textarea_page
    assert page.is_visible(page.RESULT_TEXT), "Hasil textarea tidak tampil"
    actual = page.get_result_text()
    assert actual == context.textarea_value, (
        f"Hasil '{actual}' tidak sama dengan '{context.textarea_value}'"
    )


@then("hasil textarea berisi ketiga chapter secara berurutan")
def step_textarea_chapters_result(context):
    page = context.textarea_page
    assert page.is_visible(page.RESULT_TEXT), "Hasil textarea tidak tampil"
    expected = "\n".join(context.chapters[n] for n in sorted(context.chapters))
    actual = page.get_result_text()
    assert actual == expected, f"Hasil '{actual}' tidak sama dengan '{expected}'"


@then("hasil textarea tidak tampil")
def step_textarea_result_not_displayed(context):
    page = context.textarea_page
    assert page.is_result_displayed() is False, (
        "Hasil tampil padahal textarea masih kosong"
    )


@then("textarea tunggal ditandai wajib diisi")
def step_single_textarea_required(context):
    assert context.textarea_page.is_single_textarea_required() is True


@then("chapter 1 ditandai wajib diisi")
def step_first_chapter_required(context):
    assert context.textarea_page.is_first_chapter_required() is True
