# Modul 4 - Pemrograman Lanjutan

Project ini berisi contoh dan latihan dasar Python tentang penggunaan modul dan package. Cocok untuk pemula yang ingin belajar menggunakan kode dari file lain, modul bawaan Python, dan package tambahan.

## Materi yang dipelajari

- Mengimpor modul dengan `import` dan menggunakan alias.
- Membuat modul sendiri, seperti `matematika.py`.
- Membuat package Python di folder `my_package`.
- Menggunakan modul bawaan seperti `math` dan `datetime`.
- Memasang dan menggunakan package tambahan seperti `requests`.

## Persiapan

1. Pasang Python 3 di komputer.
2. Buka terminal atau Command Prompt.
3. Pindah ke folder project ini:

   ```text
   cd path\ke\Modul4_Naya
   ```

4. Untuk menjalankan contoh yang menggunakan `requests`, pasang package tersebut:

   ```text
   python -m pip install requests
   ```

Contoh yang hanya menggunakan modul bawaan Python tidak memerlukan instalasi package tambahan.

## Menjalankan contoh

Jalankan perintah dari folder project. Contohnya:

```text
python ImportModul_math.py
python main.py
python main_package.py
python expl.py
```

`main.py`, `LatihanImportDateTime.py`, dan `LatihanImportMath.py` meminta input dari pengguna. Pada `LatihanImportMath.py`, masukkan angka nol atau positif untuk akar kuadrat dan bilangan bulat nol atau positif untuk faktorial.

`TestRequest.py` dan `InstalPaketPIP.py` membutuhkan koneksi internet karena keduanya mengirim permintaan ke situs web.

## Isi folder

| File atau folder | Keterangan |
| --- | --- |
| `matematika.py` | Modul buatan sendiri berisi operasi tambah, kurang, kali, dan bagi. |
| `main.py` | Program kalkulator sederhana yang menggunakan `matematika.py`. |
| `my_package/` | Contoh package Python buatan sendiri. |
| `main_package.py` | Contoh cara menggunakan package `my_package`. |
| `ImportModul_math.py`, `PaketModulBawaan.py` | Contoh penggunaan modul bawaan Python. |
| `LatihanImportMath.py`, `LatihanImportDateTime.py` | Latihan interaktif menggunakan `math` dan `datetime`. |
| `TestRequest.py`, `InstalPaketPIP.py` | Contoh penggunaan package tambahan `requests`. |
| `expl.py` | Contoh menghitung akar kuadrat dengan metode Newton-Raphson. |
| `AliasingModul.py`, `ContohTipeData.py` | Contoh alias modul dan tipe data dasar. |

## Catatan

Jalankan setiap file secara terpisah. Beberapa file meminta input atau mengakses internet, jadi hasilnya bergantung pada masukan dan koneksi yang tersedia.
