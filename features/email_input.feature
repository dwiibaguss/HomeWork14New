@input @email_input
Feature: Kolom Email field
  Sebagai QA engineer
  Saya ingin memastikan kolom email hanya menerima alamat email yang valid

  Background:
    Given saya membuka halaman Email field

  @positif
  Scenario: Email valid diterima dan ditampilkan sebagai hasil
    When saya memasukkan email "testing@example.com"
    And saya menekan Enter pada kolom email
    Then input email diterima

  @negatif
  Scenario: Email dengan format salah ditolak
    When saya memasukkan email "testing-email"
    And saya menekan Enter pada kolom email
    Then input email ditolak

  @negatif @batas
  Scenario: Kolom email kosong tidak bisa dikirim
    When saya mengosongkan kolom email
    And saya menekan Enter pada kolom email
    Then kolom email ditandai wajib diisi
    And hasil teks tidak tampil
