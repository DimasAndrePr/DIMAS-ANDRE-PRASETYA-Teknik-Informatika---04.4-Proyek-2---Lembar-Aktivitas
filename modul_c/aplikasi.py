import csv
from pathlib import Path
from modul_a.hash_table import HashTable, Paket
from modul_b.graph import Graph, GEDUNG
from struktur.antrean import Queue
from struktur.riwayat import RiwayatLog

tabel, graf, antrean, riwayat = HashTable(), Graph(), Queue(), RiwayatLog()
#untuk ngambil semua modul terus disiapin buat dipakai bareng

def muat():
    with open(Path(__file__).parent.parent / "data" / "data_paket.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            r["berat"] = float(r["berat"])
            tabel.insert(Paket(**r))
#untuk masukin 150 data paket dari csv ke hash table

def rute(p):
    jalur, _ = graf.bfs("A", p.gedung_tujuan)
    print("Rute:", " -> ".join(GEDUNG[v] for v in jalur))
    print(f"Transit: {max(len(jalur) - 2, 0)} | Jarak: {graf.jarak(jalur)} m")
    #untuk nampilin rute dari pos gerbang ke gedung tujuan paket

def cari_paket():
    p = tabel.search(input("Nomor resi: ").strip().upper())
    if p is None:
        print("Paket tidak ditemukan.")
    return p
#untuk minta nomor resi terus dicari di hash table

def tambah():
    resi = input("Resi baru: ").strip().upper()
    kirim, terima = input("Pengirim: ").strip(), input("Penerima: ").strip()
    for k, v in GEDUNG.items():
        if k != "A":
            print(k, v)
    tujuan = input("Kode gedung: ").strip().upper()
    try:
        berat = float(input("Berat (kg): "))
    except ValueError:
        return print("Berat harus angka.")
    if not resi or not kirim or not terima or tujuan == "A" or tujuan not in GEDUNG or berat <= 0:
        return print("Input tidak valid.")
    ok = tabel.insert(Paket(resi, kirim, terima, tujuan, berat))
    print("Tersimpan." if ok else "Resi sudah ada.")
#untuk nambah paket baru, dicek dulu inputnya bener baru disimpan

def lacak():
    p = cari_paket()
    if p:
        print(f"Indeks {tabel.hash(p.resi)} | {p.pengirim} -> {p.penerima} | {p.berat} kg | {p.status}")
        rute(p)
        #untuk liat data paket sama rute antarnya

def antre():
    p = cari_paket()
    if p and p.status == "Diproses":
        p.status = "Dalam antrean"
        antrean.enqueue(p.resi)
        print("Masuk antrean.")
    elif p:
        print("Paket sudah diantrekan.")
        #untuk masukin paket ke antrean pengiriman

def antar():
    resi = antrean.dequeue()
    while resi and tabel.search(resi) is None:   # lewati paket yang dibatalkan
        resi = antrean.dequeue()
    if resi is None:
        return print("Antrean kosong.")
    p = tabel.search(resi)
    indeks = tabel.hash(resi)
    print(f"Mengantar {resi} (indeks {indeks}) ke {GEDUNG[p.gedung_tujuan]}")
    rute(p)
    p.status = "Selesai"
    tabel.delete(resi)
    isi = "kosong" if tabel.tabel[indeks] is None else "masih berisi paket lain"
    print(f"Dihapus dari Hash Table; indeks {indeks} {isi}.")
    riwayat.tambah(f"{resi} selesai diantar ke {GEDUNG[p.gedung_tujuan]}")
    #untuk nganter paket paling depan, terus dihapus dan dicatat

def hapus():
    p = cari_paket()
    if p:
        tabel.delete(p.resi)
        riwayat.tambah(f"{p.resi} dibatalkan/dihapus")
        print("Terhapus.")
        #untuk hapus paket yang dibatalin

def lihat_riwayat():
    for catatan in riwayat:
        print(catatan)
    if riwayat.kosong():
        print("Belum ada riwayat.")
        #untuk nampilin catatan paket yang sudah diantar atau dihapus

def daftar_gedung():
    for kode, nama in GEDUNG.items():
        print(kode, nama)
        #untuk nampilin daftar kode sama nama gedung

def inspeksi():
    awal = input("Kode gedung awal: ").strip().upper()
    if awal not in GEDUNG:
        return print("Kode tidak ada.")
    print(" -> ".join(GEDUNG[v] for v in graf.dfs(awal)[0]))
    #untuk ngecek gedung yang bisa dicapai dari satu titik pakai dfs

MENU = {"1": ("Tambah paket", tambah), "2": ("Lacak paket + rute", lacak),
        "3": ("Masukkan antrean", antre), "4": ("Antar paket berikutnya", antar),
        "5": ("Hapus paket", hapus), "6": ("Riwayat", lihat_riwayat),
        "7": ("Inspeksi jalur (DFS)", inspeksi),
        "8": ("Daftar gedung", daftar_gedung)}
#untuk daftar pilihan menu, tiap nomor punya fungsinya

def jalankan():
    muat()
    print(f"{tabel.jumlah} paket dimuat.")
    while True:
        print("\n=== CampusLogix ===")
        for k, (label, _) in MENU.items():
            print(k, label)
        pilih = input("0 Keluar\nPilih: ").strip()
        if pilih == "0":
            break
        if pilih in MENU:
            MENU[pilih][1]()
        else:
            print("Pilihan tidak valid.")
            #untuk jalanin aplikasinya, menu diulang terus sampai pilih 0
