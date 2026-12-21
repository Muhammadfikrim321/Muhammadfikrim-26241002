nama = input("Masukkan nama Anda: ")
nim = input("Masukkan NIM Anda: ")
print("===============================")
dua_digit = nim[-2:]
angka=int(dua_digit)
print("Nama:", nama.title())
print("NIM:", nim)
print("Dua Digit Terakhir NIM:", dua_digit)
if angka % 2 == 0:
    print("jenis bilangan: genap")
else:
    print("jenis bilangan: ganjil")
if angka >= 50:
    print("kategori angka: 50 atau lebih")
else:
    print("kategori angka: kurang dari 50")
    print("program selesai")
    print("===============================")
