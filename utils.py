"""
Kumpulan function yang digunakan di dalam main.py, meliputi fungsi untuk memvalidasi angka, konversi suhu dari celcius - fahrenheit - kelvin.
"""

def konversi_suhu(nilai, dari, ke):
    # Celsius
    if dari == "C" and ke == "F":
        hasil = nilai * 9/5 + 32
        return f"Hasil konversi {nilai}ºC ke Fahrenheit: {round(hasil , 2)}"
    elif dari == "C" and ke == "K":
        hasil = nilai + 273.15
        return f"Hasil konversi {nilai}ºC ke Kelvin: {round(hasil , 2)}"
    
    # Fahrenheit
    elif dari == "F" and ke == "C":
        hasil = (nilai - 32) * 5/9
        return f"Hasil konversi {nilai}F ke ºC: {round(hasil , 2)}"
    elif dari == "F" and ke == "K":
        hasil = (nilai - 32) * 5/9 + 273.15
        return f"Hasil konversi {nilai}F ke Kelvin: {round(hasil , 2)}"
    
    # Kelvin
    elif dari == "K" and ke == "C":
        hasil = nilai - 273.15
        return f"Hasil konversi {nilai}K ke ºC: {round(hasil , 2)}"
    elif dari == "K" and ke == "F":
        hasil = (nilai - 273.15) * 9/5 + 32
        return f"Hasil konversi {nilai}K ke Fahrenheit: {round(hasil, 2)}"
    
    else:
        return "Hanya masukkan C/F/K!"