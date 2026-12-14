@select
Feature: Dropdown (Select input)
  Sebagai QA engineer
  Saya ingin memastikan dropdown hanya bisa dikirim jika sudah dipilih

  # ---------- SINGLE SELECT ----------
  @positif
  Scenario Outline: Memilih bahasa pemrograman lalu submit
    Given saya membuka halaman Select input
    When saya memilih bahasa "<bahasa>"
    And saya menekan tombol Submit
    Then hasil select adalah "<bahasa>"

    Examples:
      | bahasa     |
      | Python     |
      | Ruby       |
      | JavaScript |
      | Java       |
      | C#         |

  @negatif
  Scenario: Submit tanpa memilih bahasa
    Given saya membuka halaman Select input
    Then dropdown bahasa ditandai wajib diisi
    When saya menekan tombol Submit
    Then hasil select tidak tampil
    And dropdown bahasa ditandai wajib diisi

  # ---------- MULTIPLE SELECTS ----------
  @positif
  Scenario: Semua dropdown wajib diisi dan berubah valid setelah dipilih
    Given saya membuka halaman Multiple selects
    Then semua dropdown perjalanan ditandai wajib diisi
    When saya memilih tujuan "Sea", transportasi "Car", dan waktu "Today"
    Then tidak ada dropdown perjalanan yang ditandai wajib diisi

  @negatif @batas
  Scenario Outline: Submit dengan sebagian dropdown kosong
    Given saya membuka halaman Multiple selects
    When saya memilih tujuan "<tujuan>", transportasi "<transportasi>", dan waktu "<waktu>"
    Then hanya dropdown perjalanan yang kosong ditandai wajib diisi
    When saya menekan tombol Submit
    Then hasil select tidak tampil

    # tanda "-" berarti dropdown dibiarkan kosong
    Examples:
      | tujuan | transportasi | waktu | keterangan                     |
      | -      | -            | -     | semua kosong                   |
      | -      | Car          | Today | tujuan kosong                  |
      | Sea    | -            | Today | transportasi kosong            |
      | Sea    | Car          | -     | waktu kosong                   |
      | -      | -            | Today | tujuan dan transportasi kosong |
      | -      | Car          | -     | tujuan dan waktu kosong        |
      | Sea    | -            | -     | transportasi dan waktu kosong  |
