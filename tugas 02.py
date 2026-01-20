import random

def tentukan_pemenang(pilihan_pemain, pilihan_komputer):
    if pilihan_pemain == pilihan_komputer:
        return "Seri!"
    elif (pilihan_pemain == "batu" and pilihan_komputer == "gunting") or \
         (pilihan_pemain == "gunting" and pilihan_komputer == "kertas") or \
         (pilihan_pemain == "kertas" and pilihan_komputer == "batu"):
        return "Kamu menang!"
    else:
        return "Komputer menang!"

pilihan_valid = ["batu", "gunting", "kertas"]

pilihan_pemain = input("Pilih batu, gunting, atau kertas: ").lower()
while pilihan_pemain not in pilihan_valid:
    print("Pilihan tidak valid.")
    pilihan_pemain = input("Pilih batu, gunting, atau kertas: ").lower()

pilihan_komputer = random.choice(pilihan_valid)
print(f"Komputer memilih: {pilihan_komputer}")

hasil = tentukan_pemenang(pilihan_pemain, pilihan_komputer)
print(hasil)