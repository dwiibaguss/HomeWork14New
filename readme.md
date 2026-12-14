# HomeWork14 – Web UI Test Automation QA Practice

Framework otomasi pengujian tampilan dan fungsi website **[QA Practice](https://www.qa-practice.com)** menggunakan **Python + Selenium WebDriver** dengan pola **Page Object Model (POM)**.

Skenario uji ditulis dalam format cerita (**Gherkin / BDD**) dan dijalankan dengan **behave** (Cucumber untuk Python). Unit test versi **pytest** juga tersedia sebagai pembanding.

---

## Daftar Isi

1. [Teknologi](#teknologi)
2. [Struktur Proyek](#struktur-proyek)
3. [Prasyarat](#prasyarat)
4. [Instalasi](#instalasi)
5. [Konfigurasi](#konfigurasi)
6. [Menjalankan Tes BDD (behave)](#menjalankan-tes-bdd-behave)
7. [Laporan Hasil Tes](#laporan-hasil-tes)
8. [Menjalankan Tes pytest](#menjalankan-tes-pytest)
9. [Cakupan Skenario](#cakupan-skenario)
10. [Cara Kerja: Gherkin → Step → Page Object](#cara-kerja-gherkin--step--page-object)
11. [Menambah Skenario Baru](#menambah-skenario-baru)
12. [Catatan](#catatan)

---

## Teknologi

| Komponen | Fungsi | Padanan di versi Java |
|---|---|---|
| Python 3.10+ | Bahasa pemrograman | Java |
| Selenium WebDriver | Otomasi browser | Selenium WebDriver |
| behave | Menjalankan skenario Gherkin (`.feature`) | Cucumber |
| pytest | Test runner untuk unit test | JUnit |
| pip + `requirement.txt` | Manajemen dependensi | Gradle + `build.gradle` |
| behave-html-formatter | Laporan HTML hasil BDD | Cucumber HTML report |
| allure-behave / allure-pytest | Laporan Allure (opsional) | Allure |
| python-dotenv | Membaca konfigurasi dari `.env` | — |

---

## Struktur Proyek

```
HomeWork14New/
├── config/
│   └── settings.py            # BASE_URL, browser, headless, waktu tunggu
├── pages/                     # Page Object Model: 1 file per halaman
│   ├── base_page.py           # Aksi umum: click, isi teks, ambil teks, cek tampil
│   ├── home_page.py           # Halaman utama
│   ├── input_page.py          # Text input, Email field, Password field
│   ├── button_page.py         # Simple button, Looks like a button, Disabled
│   ├── checkbox_page.py       # Single checkbox, Multiple checkboxes
│   ├── select_page.py         # Select input, Multiple selects
│   └── textarea_page.py       # Single textarea, Multiple textareas
├── features/                  # Skenario BDD (Gherkin)
│   ├── browser.feature
│   ├── text_input.feature
│   ├── email_input.feature
│   ├── password_input.feature
│   ├── button.feature
│   ├── checkbox.feature
│   ├── select.feature
│   ├── textarea.feature
│   ├── environment.py         # Hooks: buka/tutup browser, screenshot saat gagal
│   └── steps/                 # Step definitions: penghubung Gherkin ↔ Page Object
│       ├── common_steps.py
│       ├── input_steps.py
│       ├── button_steps.py
│       ├── checkbox_steps.py
│       ├── select_steps.py
│       └── textarea_steps.py
├── tests/                     # Unit test versi pytest
│   ├── conftest.py            # Fixture browser
│   └── test_*.py
├── test_data/
│   └── input_data.py          # Data uji untuk pytest
├── utils/
│   ├── driver_factory.py      # Membuat WebDriver Chrome
│   └── screenshot_helper.py   # Menyimpan screenshot ke reports/screenshots/
├── reports/                   # Output laporan (diabaikan git)
├── behave.ini                 # Konfigurasi behave + formatter HTML + JUnit
├── pytest.ini                 # Konfigurasi pytest
├── requirement.txt            # Daftar dependensi
├── .env.example               # Contoh konfigurasi environment
└── README.md
```

---

## Prasyarat

- **Python 3.10 atau lebih baru**. Anotasi tipe di `tests/test_input.py` memakai sintaks `A | B`, yang butuh Python 3.10+.
- **Google Chrome** versi terbaru. Selenium 4 otomatis mengunduh ChromeDriver yang cocok lewat Selenium Manager.
- Koneksi internet ke `qa-practice.com`.
- (Opsional) **Allure CLI** jika ingin membuka laporan Allure.

---

## Instalasi

```bash
# 1. Masuk ke folder proyek
cd HomeWork14New

# 2. Buat virtual environment
python -m venv venv

# 3. Aktifkan virtual environment
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS / Linux

# 4. Install dependensi
pip install -r requirement.txt

# 5. Buat file konfigurasi
copy .env.example .env         # Windows
cp .env.example .env           # macOS / Linux
```

---

## Konfigurasi

Atur nilai di file `.env`:

| Variabel | Default | Keterangan |
|---|---|---|
| `BASE_URL` | `https://qa-practice.com` | Alamat website yang diuji |
| `BROWSER` | `chrome` | Saat ini hanya `chrome` yang didukung |
| `HEADLESS` | `false` | `true` = browser berjalan tanpa jendela (lebih cepat, cocok untuk CI) |

Pengaturan lain ada di `config/settings.py`:

| Nama | Nilai | Keterangan |
|---|---|---|
| `EXPLICIT_WAIT` | `10` | Batas waktu (detik) menunggu elemen muncul |
| `ACTION_DELAY` | `1` | Jeda (detik) sebelum klik/ketik, supaya proses terlihat. Ubah ke `0` agar tes lebih cepat |
| `PAGE_LOAD_TIMEOUT` | `30` | Batas waktu (detik) memuat halaman |

---

## Menjalankan Tes BDD (behave)

Semua perintah dijalankan dari **root folder proyek**.

```bash
# Semua skenario
behave

# Satu file fitur
behave features/text_input.feature

# Satu skenario saja (berdasarkan nomor baris)
behave features/text_input.feature:38

# Berdasarkan jenis tes
behave --tags=@positif
behave --tags=@negatif
behave --tags=@batas

# Berdasarkan halaman
behave --tags=@input
behave --tags=@button
behave --tags=@checkbox
behave --tags=@select
behave --tags=@textarea

# Smoke test (cek website bisa dibuka)
behave --tags=@smoke

# Gabungan tag: tes batas khusus di halaman input
behave --tags=@input --tags=@batas

# Cek apakah semua step sudah terhubung, tanpa membuka browser
behave --dry-run
```

Menjalankan tanpa jendela browser (headless): ubah `HEADLESS=true` di file `.env`, atau set sementara lewat terminal:

```bash
$env:HEADLESS="true"; behave                       # Windows PowerShell
HEADLESS=true behave                               # macOS / Linux
```

> Tentang `behave --dry-run`: yang perlu dicek hanya tidak ada step **undefined**. Ringkasan dry-run kadang menulis beberapa fitur sebagai `failed` (terjadi pada fitur yang diawali `Scenario Outline`). Itu bawaan behave saat dry-run, bukan kegagalan tes, karena saat dry-run tidak ada step yang benar-benar dijalankan.

### Daftar tag

| Tag | Arti |
|---|---|
| `@positif` | Input/aksi yang benar → harus berhasil |
| `@negatif` | Input/aksi yang salah → harus ditolak |
| `@batas` | Nilai di batas aturan: kosong, minimal, maksimal, melebihi maksimal |
| `@smoke` | Pengecekan dasar website bisa dibuka |
| `@input`, `@text_input`, `@email_input`, `@password_input`, `@button`, `@checkbox`, `@select`, `@textarea`, `@browser` | Halaman yang diuji |

---

## Laporan Hasil Tes

### 1. Laporan HTML (disarankan untuk dikumpulkan)

```bash
behave -f html -o reports/behave-report.html -f pretty
```

- `-f html -o reports/behave-report.html` → laporan HTML disimpan ke file.
- `-f pretty` → hasil tetap tampil di terminal.

Buka `reports/behave-report.html` di browser.

### 2. Laporan JUnit XML (otomatis)

Setiap kali `behave` dijalankan, laporan XML per fitur dibuat di `reports/junit/` (diatur di `behave.ini`). Format ini bisa dibaca Jenkins, GitLab CI, dan tools CI lainnya.

### 3. Laporan Allure (opsional)

```bash
behave -f allure_behave.formatter:AllureFormatter -o allure-results -f pretty
allure serve allure-results
```

Perintah `allure serve` membutuhkan Allure CLI yang sudah terinstall.

### 4. Screenshot saat gagal

Jika ada step yang gagal, screenshot browser otomatis disimpan ke `reports/screenshots/`. Nama file berisi nama skenario, nama step, dan waktu. Jika memakai Allure, screenshot juga dilampirkan ke laporan Allure.

---

## Menjalankan Tes pytest

```bash
# Semua unit test
pytest

# Dengan laporan HTML
pytest --html=reports/pytest-report.html --self-contained-html

# Satu file
pytest tests/test_input.py
```

---

## Cakupan Skenario

Total **58 skenario**. Jumlah per tag tidak dijumlahkan langsung, karena satu skenario bisa punya dua tag (misalnya `@negatif @batas`).

| File fitur | Halaman | Skenario | Positif | Negatif | Batas |
|---|---|---|---|---|---|
| `browser.feature` | Halaman utama | 1 | 1 | – | – |
| `text_input.feature` | Text input | 13 | 3 | 4 | 6 |
| `email_input.feature` | Email field | 3 | 1 | 2 | 1 |
| `password_input.feature` | Password field | 3 | 1 | 2 | 1 |
| `button.feature` | Buttons | 7 | 3 | 4 | – |
| `checkbox.feature` | Checkbox | 10 | 8 | 2 | 1 |
| `select.feature` | Select input | 14 | 6 | 8 | 7 |
| `textarea.feature` | Text area | 7 | 5 | 2 | 2 |
| **Total** | | **58** | **28** | **24** | **18** |

### Rincian per halaman

**Text input** (aturan: wajib diisi, hanya huruf Inggris, angka, `_` dan `-`, panjang 2–25 karakter)

| Jenis | Skenario | Hasil yang diharapkan |
|---|---|---|
| Positif | `powerful`, `123456789`, `qa_tester-01` | Teks tampil sebagai hasil |
| Negatif | `!@#$%^&*()`, `halo dunia` (spasi), `tes@123` | Ditolak (pesan error atau validasi browser) |
| Negatif | Kolom kosong | Ditandai wajib diisi, hasil tidak tampil |
| Batas | 1 karakter | Ditolak (di bawah minimal) |
| Batas | 2, 24, 25 karakter | Diterima |
| Batas | 26 dan 100 karakter | Tidak diterima utuh: ditolak, atau dipotong maksimal 25 karakter |

**Email field**: email valid diterima, format salah (`testing-email`) ditolak, kolom kosong wajib diisi.

**Password field**: password kuat (`123#QWEasd`) diterima, password lemah (`password`) ditolak, kolom kosong wajib diisi.

**Buttons**

- Simple button: klik menampilkan hasil, tanpa klik tidak ada hasil.
- Looks like a button: klik link menampilkan hasil, tanpa klik tidak ada hasil.
- Disabled: awalnya nonaktif, bisa diaktifkan lalu diklik, bisa dinonaktifkan kembali, dan tombol nonaktif tidak menghasilkan apa-apa.

**Checkbox**

- Single: label benar, bisa dicentang lalu submit, submit tanpa centang tidak menampilkan hasil.
- Multiple: 7 kombinasi pilihan (`one` sampai `one, two, three`), submit tanpa pilihan tidak menampilkan hasil.

**Select input**

- Single: 5 bahasa (Python, Ruby, JavaScript, Java, C#), submit tanpa memilih ditolak.
- Multiple: semua dropdown wajib diisi, plus 7 kombinasi dropdown kosong yang semuanya ditolak.

**Text area**

- Single: teks biasa, angka, karakter spesial, teks beberapa baris, dan textarea kosong (wajib diisi).
- Multiple: tiga chapter tampil berurutan, chapter 1 wajib diisi.

---

## Cara Kerja: Gherkin → Step → Page Object

Contoh alur satu skenario di `features/text_input.feature`:

```gherkin
Background:
  Given saya membuka halaman Text input

Scenario Outline: Teks valid diterima dan ditampilkan sebagai hasil
  When saya memasukkan teks "<teks>"
  And saya menekan Enter pada kolom teks
  Then input teks diterima
```

1. **File `.feature`** menulis skenario dalam bahasa sehari-hari.
2. **Step definition** di `features/steps/input_steps.py` mencocokkan setiap baris, lalu memanggil method Page Object:

   ```python
   @when('saya memasukkan {field:w} "{value}"')
   def step_enter_value(context, field, value):
       context.input_value = value
       getattr(context.input_page, FIELDS[field]["enter"])(value)   # -> InputPage.enter_text()
   ```

3. **Page Object** di `pages/input_page.py` berisi locator dan aksi Selenium:

   ```python
   TEXT_INPUT = (By.ID, "id_text_string")

   def enter_text(self, text):
       self.enter_text_value(self.TEXT_INPUT, text)
   ```

4. **Hooks** di `features/environment.py` membuka Chrome sebelum setiap skenario, mengambil screenshot jika ada step gagal, dan menutup browser setelah skenario selesai.

Step `When saya menekan tombol Submit` dipakai di beberapa halaman. Step `Given saya membuka halaman ...` menyimpan method submit milik halaman yang sedang aktif ke `context.submit`. Dengan begitu, satu kalimat Gherkin tetap memanggil method POM yang tepat.

---

## Menambah Skenario Baru

1. **Page Object**: jika halaman baru, buat `pages/<nama>_page.py` yang mewarisi `BasePage`, lalu isi locator dan method aksinya.
2. **Feature**: buat atau tambah skenario di `features/<nama>.feature`. Beri tag `@positif`, `@negatif`, atau `@batas`.
3. **Cek step yang belum ada**: jalankan `behave --dry-run`. behave akan menampilkan potongan kode untuk step yang belum didefinisikan.
4. **Step definition**: tambahkan ke `features/steps/<nama>_steps.py`. Step hanya memanggil method Page Object, tidak memakai Selenium secara langsung.
5. Jalankan `behave features/<nama>.feature`.

> Kalimat step harus unik. Jika dua step definition cocok dengan kalimat yang sama, behave akan menampilkan error `AmbiguousStep`.

---

## Catatan

- **Kecepatan:** `ACTION_DELAY = 1` membuat setiap klik/ketik menunggu 1 detik. Untuk menjalankan semua 58 skenario lebih cepat, ubah ke `0` dan pakai `HEADLESS=true`.
- **Tes batas >25 karakter:** jika kolom punya atribut `maxlength`, browser otomatis memotong ketikan menjadi 25 karakter. Karena itu skenario 26 dan 100 karakter dianggap lolos jika teks **tidak diterima utuh**, baik karena ditolak maupun karena dipotong.
- **Validasi "ditolak"** dianggap terpenuhi jika muncul pesan error dari server (`error_1_id_...`) **atau** browser menahan form lewat validasi HTML5, dan hasil tidak tampil.
- **Satu browser per skenario:** setiap skenario mulai dari kondisi bersih, jadi tidak saling memengaruhi meskipun urutannya diubah.
