#Latihan nilai akhir mahasiswa

#Tugas_30%
#UTS_30%
#UAS_40%

tugas = float(input("Nilai Tugas:"))
uts = float(input("Nilai UTS:"))
uas = float(input("Nilai UAS:"))

if 0 <= tugas <= 100 and 0 <= uts <= 100 and 0 <= uas <= 100:

    nilai_akhir = (0.3 * tugas) + (0.3 * uts) + (0.4 + uas)
    print("Nilai akhir:", nilai_akhir)
else:
    print("Input tidak valid")