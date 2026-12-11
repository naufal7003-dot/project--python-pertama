"""Laporan Penjualan Toko Kelontong Ales Jaya. Jalankan: python klontong.py"""

import csv
from datetime import datetime
from pathlib import Path

FILE_LAPORAN = Path(__file__).with_name("laporan_penjualan.csv")
KOLOM = ["Waktu", "Nama", "NPM", "Produk", "Harga", "Terjual", "Satuan",
         "Perhari", "Perminggu", "Perbulan", "Pertahun"]

# (nama, harga satuan, satuan jual)
PRODUK = [
    ("BERAS TOPI KOKI 5 KG", 75000, "karung"),
    ("GULA PASIR GULAKU 1 KG", 18000, "bungkus"),
    ("MINYAK GORENG BIMOLI 1 L", 19000, "botol"),
    ("TEPUNG TERIGU SEGITIGA BIRU 1 KG", 13000, "bungkus"),
    ("TELUR AYAM 1 KG", 29000, "kg"),
    ("GARAM REFINA 250 GR", 3000, "bungkus"),
    ("MIE INSTAN INDOMIE", 3500, "bungkus"),
    ("KECAP MANIS BANGO 520 ML", 24000, "botol"),
    ("SAUS SAMBAL ABC 335 ML", 16000, "botol"),
    ("KOPI SACHET RENTENG GOOD DAY", 15000, "renteng"),
    ("TEH CELUP KOTAK SARIWANGI", 7000, "kotak"),
    ("SUSU KENTAL MANIS FRISIAN FLAG", 13000, "kaleng"),
    ("AIR MINERAL LE MINERAL 600 ML", 4000, "botol"),
    ("SABUN MANDI", 5000, "batang"),
    ("SABUN CUCI PIRING SUNLIGHT", 12000, "pouch"),
    ("DETERJEN RINSO 800 GR", 22000, "bungkus"),
    ("PASTA GIGI PEPSODENT", 14000, "tube"),
    ("SAMPO SACHET RENTENG PANTENE", 10000, "renteng"),
    ("BISKUIT KALENG ROMA", 55000, "kaleng"),
    ("GAS LPG 3 KG", 22000, "tabung"),
    ("AIR GALON ISI ULANG", 7000, "galon"),
    ("WAFER NABATI", 2000, "pcs"),
    ("MARJAN 460 ML", 17000, "botol"),
    ("MARGARIN BLUE BAND 200 GR", 7000, "bungkus"),
]


def rupiah(nilai):
    return f"Rp. {nilai:,}".replace(",", ".") + ",00"


def input_angka(pesan, minimal, maksimal):
    while True:
        teks = input(pesan).strip()
        if teks.isdecimal() and minimal <= int(teks) <= maksimal:
            return int(teks)
        print(f"Input tidak valid! Masukkan angka {minimal} - {maksimal}")


def tampilkan_produk():
    print("\n" + " DAFTAR PRODUK ".center(55, "="))
    for no, (nama, harga, _) in enumerate(PRODUK, 1):
        print(f"{no:>2}. {nama:<34}: {rupiah(harga)}")


def buat_laporan():
    nama = input("\nNama : ").strip()
    npm = input("NPM  : ").strip()
    tampilkan_produk()

    banyak = input_angka(f"\nJumlah produk yang dilaporkan (1-{len(PRODUK)}): ", 1, len(PRODUK))
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    dipilih, baris = set(), []

    for i in range(1, banyak + 1):
        print(f"\nProduk ke-{i}")
        while True:
            nomor = input_angka(f"Pilih produk (1-{len(PRODUK)}): ", 1, len(PRODUK))
            if nomor not in dipilih:
                break
            print("Produk ini sudah dipilih.")
        dipilih.add(nomor)

        produk, harga, satuan = PRODUK[nomor - 1]
        jumlah = input_angka("Terjual perhari : ", 0, 100000)
        hari = harga * jumlah
        baris.append(dict(zip(KOLOM, [waktu, nama, npm, produk, harga, jumlah, satuan,
                                      hari, hari * 7, hari * 30, hari * 360])))
    return baris


def cetak_laporan(baris):
    print("\n" + "=" * 55)
    print(f"Nama : {baris[0]['Nama']}\nNPM  : {baris[0]['NPM']}")
    for i, b in enumerate(baris, 1):
        print(f"\nProduk {i}: {b['Produk']}")
        print(f"Harga Produk        : {rupiah(b['Harga'])}")
        print(f"Terjual Perhari     : {b['Terjual']} {b['Satuan']}")
        for periode in ("Perhari", "Perminggu", "Perbulan", "Pertahun"):
            print(f"Penjualan {periode:<10}: {rupiah(b[periode])}")

    print("\n" + "=" * 55)
    for periode in ("Perhari", "Perminggu", "Perbulan", "Pertahun"):
        total = sum(b[periode] for b in baris)
        print(f"Total Penjualan {periode:<10}: {rupiah(total)}")

    terlaris = max(baris, key=lambda b: b["Perhari"])
    if terlaris["Perhari"] > 0:
        print(f"Penjualan terbesar        : {terlaris['Produk']}")
    print("*Mingguan, bulanan, dan tahunan adalah perkiraan (7, 30, 360 hari).")
    print("=" * 55)


def simpan_laporan(baris):
    try:
        baru = not FILE_LAPORAN.exists()
        # utf-8-sig dan ";" agar rapi saat dibuka di Excel berbahasa Indonesia
        with FILE_LAPORAN.open("a", newline="", encoding="utf-8-sig" if baru else "utf-8") as f:
            penulis = csv.DictWriter(f, fieldnames=KOLOM, delimiter=";")
            if baru:
                penulis.writeheader()
            penulis.writerows(baris)
        print(f"Laporan disimpan ke {FILE_LAPORAN.name}")
    except OSError:
        print("Gagal menyimpan. Tutup file laporan jika sedang dibuka, lalu coba lagi.")


def lihat_riwayat():
    if not FILE_LAPORAN.exists():
        print("Belum ada laporan tersimpan.")
        return
    ringkas = {}
    with FILE_LAPORAN.open(newline="", encoding="utf-8-sig") as f:
        for b in csv.DictReader(f, delimiter=";"):
            kunci = (b["Waktu"], b["Nama"])
            ringkas[kunci] = ringkas.get(kunci, 0) + int(b["Perhari"])
    print("\n" + " RIWAYAT LAPORAN ".center(55, "="))
    for (waktu, nama), total in ringkas.items():
        print(f"{waktu} | {nama:<15} | {rupiah(total)}")


def main():
    print(" SELAMAT DATANG DI TOKO KELONTONG ALES JAYA ".center(60, "="))
    print(" MENJUAL SEMBAKO DAN KEBUTUHAN HARIAN ".center(60, "="))
    print("Jln. Ki Hajar Dewantara No.15a, METRO".center(60))

    while True:
        print("\n1. Buat laporan\n2. Lihat riwayat\n3. Daftar produk\n0. Keluar")
        menu = input_angka("Pilih menu: ", 0, 3)
        if menu == 1:
            baris = buat_laporan()
            cetak_laporan(baris)
            simpan_laporan(baris)
        elif menu == 2:
            lihat_riwayat()
        elif menu == 3:
            tampilkan_produk()
        else:
            print("\nTerima kasih, laporan penjualan selesai.")
            break


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram ditutup.")