# Mini Compiler Ekspresi Aritmatika

## Deskripsi

Mini Compiler Ekspresi Aritmatika merupakan program sederhana yang dibuat menggunakan bahasa Python untuk mensimulasikan tahapan utama proses kompilasi. Program ini menerima sebuah ekspresi aritmatika sebagai input, kemudian menampilkan hasil dari setiap tahapan kompilasi mulai dari Analisis Leksikal, Analisis Sintaksis (AST), Analisis Semantik, hingga menghasilkan Three-Address Code (TAC).

Program ini dibuat sebagai tugas Proyek Akhir mata kuliah Compiler/Komplier.

---

## Tujuan

Tujuan dari program ini adalah:

- Memahami proses kerja compiler.
- Mengimplementasikan tahapan kompilasi secara sederhana.
- Menampilkan representasi Abstract Syntax Tree (AST).
- Menghasilkan Three-Address Code (TAC) dari sebuah ekspresi aritmatika.

---

## Konstruksi yang Dipilih

Ekspresi Aritmatika

Contoh:

```text
a = b + c * d;
```

---

## Grammar (BNF)

```bnf
<assignment> ::= <identifier> "=" <expression> ";"

<expression> ::= <expression> "+" <term>
               | <expression> "-" <term>
               | <term>

<term> ::= <term> "*" <factor>
         | <term> "/" <factor>
         | <factor>

<factor> ::= <identifier>
           | <number>
           | "(" <expression> ")"

<identifier> ::= letter(letter|digit)*

<number> ::= digit+
```

---

## Tahapan Kompilasi

### 1. Analisis Leksikal (Lexical Analysis)

Tahap ini memecah source code menjadi token-token.

Contoh input:

```text
a = b + c * d;
```

Output:

```text
['a', '=', 'b', '+', 'c', '*', 'd', ';']
```

---

### 2. Analisis Sintaksis (Syntax Analysis)

Token yang dihasilkan akan diperiksa berdasarkan grammar yang telah ditentukan, kemudian dibentuk menjadi Abstract Syntax Tree (AST).

Contoh AST:

```text
=
├── a
└── +
    ├── b
    └── *
        ├── c
        └── d
```

---

### 3. Analisis Semantik (Semantic Analysis)

Tahap ini memeriksa apakah variabel yang digunakan pada ekspresi valid dan memastikan ekspresi dapat diproses.

Jika valid, program akan menampilkan:

```text
Semantik Valid
```

---

### 4. Three-Address Code (TAC)

AST kemudian diterjemahkan menjadi Three-Address Code.

Contoh:

```text
t1 = c * d
t2 = b + t1
a = t2
```

---

## Cara Menjalankan Program

### 1. Pastikan Python sudah terinstal.

Cek versi Python:

```bash
python --version
```

atau

```bash
python3 --version
```

---

### 2. Jalankan program

```bash
python mini_compiler_aritmatika.py
```

---

### 3. Masukkan ekspresi

Contoh:

```text
a = b + c * d;
```

atau

```text
hasil = (a+b)*c;
```

atau

```text
total = harga * jumlah + pajak;
```

---

## Contoh Output

```
=== TOKEN ===

['a', '=', 'b', '+', 'c', '*', 'd', ';']

=== AST ===

=
├── a
└── +
    ├── b
    └── *
        ├── c
        └── d

=== SEMANTIK ===

Semantik Valid

=== THREE ADDRESS CODE ===

t1 = c * d
t2 = b + t1
a = t2
```

---

## Fitur Program

- Analisis Leksikal
- Analisis Sintaksis
- Abstract Syntax Tree (AST)
- Analisis Semantik
- Three-Address Code (TAC)
- Mendukung operator:
  - +
  - -
  - *
  - /
- Mendukung tanda kurung `()`
- Mendukung angka
- Mendukung nama variabel bebas

---

## Struktur Program

```
mini_compiler_aritmatika.py
README.md
```

---

## Kesimpulan

Program Mini Compiler Ekspresi Aritmatika berhasil mensimulasikan proses kompilasi sederhana melalui empat tahapan utama, yaitu:

1. Analisis Leksikal
2. Analisis Sintaksis
3. Analisis Semantik
4. Generasi Three-Address Code (TAC)

Program ini diharapkan dapat membantu memahami konsep dasar compiler, khususnya bagaimana sebuah ekspresi diproses sebelum diterjemahkan menjadi kode tingkat rendah.

---

## Nama

**Nama:** OKI Herdiyanto

**Mata Kuliah:** Compiler / Kompilasi

**Proyek Akhir:** Representasi Tahapan Kompilasi Menggunakan Ekspresi Aritmatika