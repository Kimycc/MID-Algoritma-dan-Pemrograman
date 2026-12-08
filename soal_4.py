# NIM  : 22615001
# Nama : Mustakim
# Soal 4 - Antrean Konsultasi Mahasiswa

# Masukan: list antrean (pisahkan dengan koma), nama_baru, nama_prioritas
teks_antrean = input("Masukkan antrean (pisahkan dengan koma) : ")
antrean = [nama.strip() for nama in teks_antrean.split(",")]
nama_baru = input("Masukkan nama baru                       : ")
nama_prioritas = input("Masukkan nama prioritas                  : ")

antrean.append(nama_baru)          # tambah di belakang
antrean.insert(0, nama_prioritas)  # sisipkan di depan
dilayani = antrean.pop(0)          # layani orang pertama

print()
print(f"Dilayani       : {dilayani}")
print(f"Sisa antrean   : {antrean}")
print(f"Jumlah tersisa : {len(antrean)}")
print(f"Dua terdepan   : {antrean[:2]}")