from utils import (konversi_suhu)

print("="*8, "KONVERSI SUHU", "="*8)

while True:
    try:
        nilai = int(input("Masukkan angka suhu: "))
        dari = input("Dari satuan (C/F/K): ").upper()
        ke = input("Ke satuan (C/F/K): ").upper()
        print(konversi_suhu(nilai,dari,ke))
    except ValueError:
        print("Angka tidak valid")
        
    ulang = input("Apakah anda ingin mengkonversi lagi? (y/n): ".lower())
    if ulang != "y":
        print("Goodbye...")
        break