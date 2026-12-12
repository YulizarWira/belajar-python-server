print("=" * 40)
print("   PROGRAM PENGHITUNG LUAS SEGITIGA")
print("=" * 40)

alas = float(input("Masukkan panjang alas (cm)   : "))
tinggi = float(input("Masukkan tinggi segitiga (cm): "))

luas = 0.5 * alas * tinggi

print("-" * 40)
print(f"Luas Segitiga = 0.5 x {alas} x {tinggi}")
print(f"Hasil Luas    = {luas} cm^2")
print("=" * 40)