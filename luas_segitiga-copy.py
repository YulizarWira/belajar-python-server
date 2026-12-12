print("=" * 45)
print("  KALKULATOR LUAS SEGITIGA (VERSI UPDATE)")
print("=" * 45)

alas = float(input("Masukkan panjang alas (cm)   : "))
tinggi = float(input("Masukkan tinggi segitiga (cm): "))

luas = 0.5 * alas * tinggi

print("-" * 45)
print("Rumus      : 1/2 x alas x tinggi")
print(f"Perhitungan: 0.5 x {alas} x {tinggi}")
print(f"Hasil Akhir: {luas:.2f} cm^2")
print("Status     : Berhasil diupdate via Git Pull!")
print("=" * 45)