@smoke @browser
Feature: Membuka website QA Practice
  Sebagai QA engineer
  Saya ingin memastikan website QA Practice bisa dibuka
  Agar pengujian halaman lain dapat dijalankan

  @positif
  Scenario: Website QA Practice berhasil dibuka
    Given saya membuka website QA Practice
    Then URL halaman mengandung "qa-practice.com"
    And judul halaman tidak kosong
