# NIM  : 22615001
# Nama : Mustakim
# Soal 1 - Kartu Peserta Praktikum

nama = input("Masukkan nama  : ")
nim = input("Masukkan NIM   : ")
kelas = input("Masukkan kelas : ")

nama = nama.strip().title()
kelas = kelas.strip().upper()
kode = kelas + "-" + nim[-3:]

print()
print(f"{'Nama':<6}: {nama}")
print(f"{'NIM':<6}: {nim}")
print(f"{'Kelas':<6}: {kelas}")
print(f"{'Kode':<6}: {kode}")