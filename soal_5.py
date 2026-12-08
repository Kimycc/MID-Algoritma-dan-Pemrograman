# NIM  : 22615001
# Nama : Mustakim
# Soal 5 - Arsip Peserta Praktikum

NAMA_FILE = "peserta_praktikum.txt"

# Masukan: 3 nama awal dan 1 peserta baru
peserta_awal = []
for i in range(1, 4):
    peserta_awal.append(input(f"Masukkan peserta awal ke-{i} : "))
peserta_baru = input("Masukkan peserta baru         : ")

# Susun teks awal: satu nama per baris, termasuk '\n' setelah nama terakhir
teks_awal = "\n".join(peserta_awal) + "\n"

# Tulis dengan mode 'w' (menimpa isi lama), lalu file otomatis tertutup
with open(NAMA_FILE, "w", encoding="utf-8") as f:
    f.write(teks_awal)

# Tambahkan satu nama dengan mode 'a'
with open(NAMA_FILE, "a", encoding="utf-8") as f:
    f.write(peserta_baru + "\n")

# Baca seluruh isi dengan mode 'r' dan tampilkan
with open(NAMA_FILE, "r", encoding="utf-8") as f:
    isi = f.read()

print()
print("Isi file:")
print(isi, end="")