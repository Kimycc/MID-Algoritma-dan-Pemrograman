# NIM  : 22615001
# Nama : Mustakim
# Soal 2 - Nota Pembelian Paket Praktikum

# Masukan: tuple produk (nama, harga) dan jumlah pembelian
nama_paket = input("Masukkan nama paket : ")
harga = float(input("Masukkan harga      : "))
jumlah = int(input("Masukkan jumlah     : "))
produk = (nama_paket, harga)

# Validasi: harga tidak negatif, jumlah positif
if produk[1] < 0 or jumlah <= 0:
    print("Input tidak valid (harga tidak boleh negatif, jumlah harus positif).")
else:
    nama, harga = produk
    subtotal = harga * jumlah

    # Satu if-else: diskon 10% jika subtotal >= 150000
    if subtotal >= 150000:
        diskon = 0.10 * subtotal
    else:
        diskon = 0

    bayar = subtotal - diskon

    # Nama rata kiri, angka rata kanan, 2 desimal
    print()
    print(f"{'Nama Paket':<12}: {nama:<15}")
    print(f"{'Jumlah':<12}: {jumlah:>15d}")
    print(f"{'Harga':<12}: {harga:>15.2f}")
    print(f"{'Subtotal':<12}: {subtotal:>15.2f}")
    print(f"{'Diskon':<12}: {diskon:>15.2f}")
    print(f"{'Bayar':<12}: {bayar:>15.2f}")