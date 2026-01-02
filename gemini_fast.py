import time
import sys

# Menggunakan konstanta agar mudah diubah di masa depan
TARIF_PPN = 0.11
TARIF_PPH23 = 0.02

def hitung_pajak(harga, pilihan):
    """Menghitung pajak berdasarkan pilihan user"""
    ppn = harga * TARIF_PPN
    pph23 = harga * TARIF_PPH23 if pilihan == "2" else 0
    total = harga + ppn + pph23
    return ppn, pph23, total

def format_rupiah(angka):
    """Fungsi pembantu untuk format mata uang"""
    return "Rp {:,.0f}".format(angka).replace(",", ".")

def simpan_ke_file(filename, konten):
    """Fungsi untuk menangani animasi simpan dan penulisan file"""
    with open(filename, 'w') as file:
        file.write(konten)
    
    for i in range(5):
        sys.stdout.write(f"\rMenyimpan data di {filename}" + "." * (i+1))
        sys.stdout.flush()
        time.sleep(0.3)
    print(f"\nData berhasil disimpan di {filename}!")

def main():
    try:
        harga_barang = float(input("Masukkan harga barang: "))
    except ValueError:
        print("Error: Harap masukkan angka yang valid.")
        return

    pilihan = ""
    while pilihan not in ["1", "2"]:
        pilihan = input("Hitung PPN saja (1) atau PPN & PPh23 (2)? (1/2): ")
        if pilihan not in ["1", "2"]:
            print("Pilihan tidak valid.")

    # Eksekusi perhitungan sekali saja
    ppn, pph23, total = hitung_pajak(harga_barang, pilihan)

    # Tampilkan hasil
    print("-" * 30)
    print(f"HPP             : {format_rupiah(harga_barang)}")
    print(f"PPN (11%)       : {format_rupiah(ppn)}")
    if pilihan == "2":
        print(f"PPh23 (2%)      : {format_rupiah(pph23)}")
    print(f"Total           : {format_rupiah(total)}")
    print("-" * 30)

    # Export Data
    save_export = input("Apakah Anda ingin menyimpan data ini? (y/n): ").lower()
    if save_export == 'y':
        filename = "HPP_PPN.txt" if pilihan == "1" else "HPP_PPN_PPH23.txt"
        
        # Susun string konten agar rapi
        konten = (f"Harga Barang: {format_rupiah(harga_barang)}\n"
                  f"PPN: {format_rupiah(ppn)}\n")
        if pilihan == "2":
            konten += f"PPh23: {format_rupiah(pph23)}\n"
        konten += f"Total: {format_rupiah(total)}\n"
        
        simpan_ke_file(filename, konten)
    else:
        print("Data tidak tersimpan.")

    print("Menutup program...")

if __name__ == "__main__":
    main()