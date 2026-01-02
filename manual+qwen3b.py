# Fungsi perhitungan pajak pph23 dan ppn
# ppn adalah 11%
# pph23 adalah 2%

# definisi harga barang
import time
import sys


harga_barang=[]
ppn=[]
pph23=[]
total_harga=[]
# perhitungan ppn
def hitung_ppn(harga):
    ppn=harga* 0.11

    return ppn

# perhitungan pajak pph23
def hitung_pph23(harga):
    pph23= harga * 0.02
    return pph23

# Ketika run program, di CLI diminta memasukkan harga barang
harga_barang = float(input("Masukkan harga barang: "))
# Kemudian memilih apakah ppn saja atau ppn dan pph23
pilihan=[]
pilihan = input("Apakah ingin menghitung ppn saja (1) atau ppn dan pph23 (2)? (1/2): ")
while pilihan != "1" and pilihan != "2":
    print("Pilihan tidak valid. Silakan coba lagi.")
    pilihan = input("Apakah ingin menghitung ppn saja (1) atau ppn dan pph23 (2)? (1/2): ")
#jika pilihan adalah ppn, maka program akan menampilkan harga barang dengan ppn saja
#jika pilihan adalah ppn+pph23, maka program akan menampilkan harga barang dengan ppn dan pph23
if pilihan == "1":
    print("HPP          : Rp ", "{:,}".format(harga_barang))
    print("PPN (11%)    : Rp ", "{:,}".format(hitung_ppn(harga_barang)))
    print("Total        : Rp ", "{:,}".format(harga_barang + hitung_ppn(harga_barang)))
elif pilihan == "2":
    print("HPP                      : Rp ", "{:,}".format(harga_barang))
    print("PPN (11%)                : Rp ", "{:,}".format(hitung_ppn(harga_barang)))
    print("PPH23 (2%)               : Rp ", "{:,}".format(hitung_pph23(harga_barang)))
    print("Total (ppn dan pph23)    : Rp ", "{:,}".format(harga_barang + hitung_pph23 (harga_barang) + hitung_ppn(harga_barang)))

# imput y/n untuk save/export data ke .txt
save_export = input("Apakah Anda ingin menyimpan data ini? (y/n): ")
if save_export == "y" and pilihan == "1":
    with open('HPP+PPN.txt', 'w') as file:
        file.write(f"Harga Barang: Rp {harga_barang} \n")
        file.write(f"PPN: Rp {hitung_ppn(harga_barang)}\n")
        file.write(f"Total: Rp { harga_barang + hitung_ppn(harga_barang)}\n")
        for i in range(5):
            sys.stdout.write("\rMenyimpan data di HPP+PPN.txt" + "." * (i+1))
            sys.stdout.flush()
            time.sleep(0.5)
        print("\n")
        print("Data telah disimpan dengan sukses di HPP+PPN.txt")
        print("Menutup program...")

elif save_export == "y" and pilihan == "2":
    with open('HPP+PPN+PPN23.txt', 'w') as file:
        file.write(f"Harga Barang: Rp {harga_barang} \n")
        file.write(f"PPN: Rp {hitung_ppn(harga_barang)}\n")
        file.write(f"PPH23: Rp {hitung_pph23(harga_barang)}\n")
        file.write(f"Total: Rp { harga_barang + hitung_ppn(harga_barang) + hitung_pph23 (harga_barang)} \n")
        for i in range(5):
            sys.stdout.write("\rMenyimpan data di HPP+PPN+PPH23.txt" + "." * (i+1))
            sys.stdout.flush()
            time.sleep(0.5)
        print("\n")
        print("Data telah disimpan dengan sukses di HPP+PPN+PPH23.txt!")
        print("Menutup program...")
else:
    print("Data tidak tersimpan")
    for i in range(5):
        sys.stdout.write("\rMenutup program" + "." * (i+1))
        sys.stdout.flush()
        time.sleep(0.5)
    print("")
