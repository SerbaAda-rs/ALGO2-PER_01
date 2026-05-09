print("=" * 50)
print("     PROGRAM HITUNG RATA-RATA NILAI MAHASISWA")
print("=" * 50)

# Input jumlah mahasiswa
jumlah_mahasiswa = int(input("\nBerapa jumlah mahasiswa? "))

# List untuk menyimpan nilai dan nama
nama_mahasiswa = []
nilai_mahasiswa = []

# Input nama dan nilai setiap mahasiswa
print("\n--- INPUT DATA MAHASISWA ---")
for i in range(jumlah_mahasiswa):
    nama = input(f"Nama mahasiswa ke-{i+1}: ")
    nilai = float(input(f"Nilai {nama}: "))
    
    nama_mahasiswa.append(nama)
    nilai_mahasiswa.append(nilai)
    print()

# Hitung rata-rata
total_nilai = sum(nilai_mahasiswa)
rata_rata = total_nilai / jumlah_mahasiswa

# Tampilkan hasil
print("\n" + "=" * 50)
print("           HASIL PERHITUNGAN")
print("=" * 50)
print("\nDaftar Nilai Mahasiswa:")
print("-" * 50)

for i in range(jumlah_mahasiswa):
    print(f"{i+1}. {nama_mahasiswa[i]:<20} = {nilai_mahasiswa[i]}")

print("-" * 50)
print(f"Total Nilai       : {total_nilai}")
print(f"Jumlah Mahasiswa  : {jumlah_mahasiswa}")
print(f"Rata-rata Nilai   : {rata_rata:.2f}")
print("=" * 50)

# Status kelulusan based on rata-rata
if rata_rata >= 70:
    status = "✓ LULUS"
else:
    status = "✗ TIDAK LULUS"

print(f"\nStatus: {status}")
print("=" * 50)
