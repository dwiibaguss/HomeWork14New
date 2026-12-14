@button
Feature: Tombol (Buttons)
  Sebagai QA engineer
  Saya ingin memastikan tombol di halaman Buttons bekerja sesuai kondisinya

  Background:
    Given saya membuka halaman Simple button

  # ---------- SIMPLE BUTTON ----------
  @positif
  Scenario: Klik tombol Submit menampilkan hasil
    When saya menekan tombol Submit
    Then hasil klik tombol tampil

  @negatif
  Scenario: Tanpa klik tombol, hasil tidak tampil
    Then hasil klik tombol tidak tampil

  # ---------- LOOKS LIKE A BUTTON ----------
  @positif
  Scenario: Klik link yang terlihat seperti tombol menampilkan hasil
    Given saya membuka tab Looks like a button
    When saya menekan link yang terlihat seperti tombol
    Then hasil klik tombol tampil

  @negatif
  Scenario: Tanpa klik link, hasil tidak tampil
    Given saya membuka tab Looks like a button
    Then hasil klik tombol tidak tampil

  # ---------- DISABLED BUTTON ----------
  @positif
  Scenario: Tombol yang diaktifkan bisa diklik dan menampilkan hasil
    Given saya membuka tab Disabled
    Then tombol Submit dalam keadaan nonaktif
    When saya mengubah status tombol menjadi "enabled"
    Then tombol Submit dalam keadaan aktif
    When saya menekan tombol Submit
    Then hasil klik tombol tampil

  @negatif
  Scenario: Tombol nonaktif tidak menghasilkan apa-apa
    Given saya membuka tab Disabled
    Then tombol Submit dalam keadaan nonaktif
    And hasil klik tombol tidak tampil

  @negatif
  Scenario: Tombol bisa dikembalikan ke kondisi nonaktif
    Given saya membuka tab Disabled
    When saya mengubah status tombol menjadi "enabled"
    Then tombol Submit dalam keadaan aktif
    When saya mengubah status tombol menjadi "disabled"
    Then tombol Submit dalam keadaan nonaktif
