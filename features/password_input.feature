@input @password_input
Feature: Kolom Password field
  Sebagai QA engineer
  Saya ingin memastikan kolom password hanya menerima password yang memenuhi aturan

  Background:
    Given saya membuka halaman Password field

  @positif
  Scenario: Password valid diterima dan ditampilkan sebagai hasil
    When saya memasukkan password "123#QWEasd"
    And saya menekan Enter pada kolom password
    Then input password diterima

  @negatif
  Scenario: Password yang tidak memenuhi aturan ditolak
    When saya memasukkan password "password"
    And saya menekan Enter pada kolom password
    Then input password ditolak

  @negatif @batas
  Scenario: Kolom password kosong tidak bisa dikirim
    When saya mengosongkan kolom password
    And saya menekan Enter pada kolom password
    Then kolom password ditandai wajib diisi
    And hasil teks tidak tampil
