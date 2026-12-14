@textarea
Feature: Text area
  Sebagai QA engineer
  Saya ingin memastikan isi textarea terkirim apa adanya

  # ---------- SINGLE TEXTAREA ----------
  @positif
  Scenario Outline: Mengisi textarea tunggal lalu submit
    Given saya membuka halaman Single textarea
    When saya mengisi textarea dengan "<teks>"
    And saya menekan tombol Submit
    Then hasil textarea sama dengan teks yang dimasukkan

    Examples:
      | teks                           |
      | This is my first textarea test |
      | 1234567890                     |
      | !@#$%^&*()                     |

  @positif
  Scenario: Mengisi textarea tunggal dengan beberapa baris
    Given saya membuka halaman Single textarea
    When saya mengisi textarea dengan teks berikut:
      """
      Testing textarea with multiple lines
      Line two
      Line three
      """
    And saya menekan tombol Submit
    Then hasil textarea sama dengan teks yang dimasukkan

  @negatif @batas
  Scenario: Textarea tunggal kosong tidak bisa dikirim
    Given saya membuka halaman Single textarea
    Then textarea tunggal ditandai wajib diisi
    When saya menekan tombol Submit
    Then hasil textarea tidak tampil

  # ---------- MULTIPLE TEXTAREAS ----------
  @positif
  Scenario: Mengisi tiga chapter lalu submit
    Given saya membuka halaman Multiple textareas
    When saya mengisi chapter 1 dengan "First chapter content"
    And saya mengisi chapter 2 dengan "Second chapter content"
    And saya mengisi chapter 3 dengan "Third chapter content"
    And saya menekan tombol Submit
    Then hasil textarea berisi ketiga chapter secara berurutan

  @negatif @batas
  Scenario: Chapter pertama wajib diisi
    Given saya membuka halaman Multiple textareas
    Then chapter 1 ditandai wajib diisi
