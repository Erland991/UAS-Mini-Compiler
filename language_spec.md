Mini-Compiler — Spesifikasi Bahasa (Jawa, Yogyakarta)

Tujuan: Bahasa pemrograman minimal dengan keyword dan fungsi built-in berbahasa Jawa.

1. Kata kunci (keywords) — padanan Jawa:
- `yen` : if
- `liyane` : else
- `nalika` : while
- `kanggo` : for
- `gawe` : def / function
- `bali` : return
- `mandheg` : break
- `terus` : continue
- `saka` : from / import (module)
- `lan` : and
- `utawa` : or
- `ora` : not
- `ben` : True
- `ora_ben` : False
- `nil` : None

2. Fungsi bawaan (built-ins) — padanan Jawa:
- `tampil` -> `print`
- `panjenengan_len` -> `len` (panjenengan_len berarti panjang)
- `gawe_list` -> `list`
- `gawe_str` -> `str`
- `gawe_int` -> `int`
- `inpute` -> `input`

3. Tipe data: `angka` (number), `teks` (string), `lista` (list), `beneran` (bool), `kosong` (none)
(Internal tetap gunakan Python types, ini hanya kata kewajiban di surface syntax.)

4. Contoh program sederhana:

# Contoh: Hello World lan kondisi

```
gawe salam():
    tampil("Sugeng rawuh saka Yogyakarta")

yen panjenengan_len(inpute("Jenengmu: ")) > 0:
    salam()
liyane:
    tampil("Ora ono jeneng")
```

5. Notasi dan aturan singkat:
- Indentasi: pakai 4 spasi (sama kaya Python)
- Komentar: `# komentar` (sama kaya Python)
- Statement akhir ora perlu titik koma

6. Langkah berikutnya:
- Definisikan grammar (BNF) lan tabel simbol
- Implementasi LEXER supaya nyetak token adhedhasar kata kunci iki

Catetan: Yen panjenengan kepengin nganggo istilah Jawa luwih lokal (contoh: "mlebet" kanggo `input`), sebutno saiki supaya aku sesuaikan kabeh mapping.
