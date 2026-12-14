@input @text_input
Feature: Kolom Text input
  Sebagai QA engineer
  Saya ingin memastikan kolom "Text string" hanya menerima input yang valid
  Aturan kolom: wajib diisi, hanya huruf Inggris, angka, underscore (_) dan tanda hubung (-),
  panjang minimal 2 dan maksimal 25 karakter, dikirim dengan menekan Enter

  Background:
    Given saya membuka halaman Text input

  # ---------- TES POSITIF ----------
  @positif
  Scenario Outline: Teks valid diterima dan ditampilkan sebagai hasil
    When saya memasukkan teks "<teks>"
    And saya menekan Enter pada kolom teks
    Then input teks diterima

    Examples:
      | teks         |
      | powerful     |
      | 123456789    |
      | qa_tester-01 |

  # ---------- TES NEGATIF ----------
  @negatif
  Scenario Outline: Teks dengan karakter tidak valid ditolak
    When saya memasukkan teks "<teks>"
    And saya menekan Enter pada kolom teks
    Then input teks ditolak

    Examples:
      | teks       |
      | !@#$%^&*() |
      | halo dunia |
      | tes@123    |

  @negatif
  Scenario: Kolom teks kosong tidak bisa dikirim
    When saya mengosongkan kolom teks
    And saya menekan Enter pada kolom teks
    Then kolom teks ditandai wajib diisi
    And hasil teks tidak tampil

  # ---------- TES BATAS (BOUNDARY) ----------
  @batas
  Scenario Outline: Panjang teks di sekitar batas minimal dan maksimal
    When saya memasukkan teks sepanjang <panjang> karakter
    And saya menekan Enter pada kolom teks
    Then input teks <hasil>

    Examples:
      | panjang | hasil    |
      | 1       | ditolak  |
      | 2       | diterima |
      | 24      | diterima |
      | 25      | diterima |

  @batas
  Scenario Outline: Teks yang lebih panjang dari 25 karakter tidak diterima utuh
    When saya memasukkan teks sepanjang <panjang> karakter
    And saya menekan Enter pada kolom teks
    Then kolom teks tidak menerima lebih dari 25 karakter

    Examples:
      | panjang |
      | 26      |
      | 100     |
