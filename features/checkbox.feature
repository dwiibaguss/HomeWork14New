@checkbox
Feature: Checkbox
  Sebagai QA engineer
  Saya ingin memastikan checkbox tunggal dan checkbox ganda mengirim pilihan yang benar

  # ---------- SINGLE CHECKBOX ----------
  @positif
  Scenario: Mencentang checkbox tunggal lalu submit
    Given saya membuka halaman Single checkbox
    Then label checkbox adalah "Select me or not"
    When saya mencentang checkbox tunggal
    Then checkbox tunggal dalam keadaan tercentang
    And tombol Submit checkbox aktif
    When saya menekan tombol Submit
    Then hasil checkbox memuat "Select me or not"

  @negatif
  Scenario: Submit checkbox tunggal tanpa mencentang
    Given saya membuka halaman Single checkbox
    Then checkbox tunggal tidak tercentang
    And tombol Submit checkbox aktif
    When saya menekan tombol Submit
    Then hasil checkbox tidak tampil

  # ---------- MULTIPLE CHECKBOXES ----------
  @positif
  Scenario Outline: Kombinasi checkbox ganda menampilkan pilihan yang benar
    Given saya membuka halaman Multiple checkboxes
    When saya mencentang checkbox "<pilihan>"
    And saya menekan tombol Submit
    Then hasil checkbox adalah "<hasil>"

    Examples:
      | pilihan         | hasil           |
      | one             | one             |
      | two             | two             |
      | three           | three           |
      | one, two        | one, two        |
      | one, three      | one, three      |
      | two, three      | two, three      |
      | one, two, three | one, two, three |

  @negatif @batas
  Scenario: Submit checkbox ganda tanpa memilih apa pun
    Given saya membuka halaman Multiple checkboxes
    When saya menekan tombol Submit
    Then hasil checkbox tidak tampil
