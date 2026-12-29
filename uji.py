import csv, time
from pathlib import Path
from modul_a.hash_table import HashTable, Paket
from modul_b.graph import Graph

def waktu_cari(t, resi):
    mulai = time.perf_counter_ns()
    for _ in range(300):
        for r in resi:
            t.search(r)
    return (time.perf_counter_ns() - mulai) / (300 * len(resi)) / 1000
#untuk ngukur rata-rata lama nyari satu paket

class TabelUji(HashTable):
    def _resize(self):
        resi = []
        for node in self.tabel:
            while node:
                resi.append(node.paket.resi)
                node = node.next
        sebelum = (self.ukuran, self.load_factor(), self.jumlah_collision(), waktu_cari(self, resi))
        super()._resize()
        sesudah = (self.ukuran, self.load_factor(), self.jumlah_collision(), waktu_cari(self, resi))
        for label, (m, lf, c, w) in (("sebelum", sebelum), ("sesudah", sesudah)):
            print(f"{len(resi):>3} data {label}: M={m:<3} LF={lf:.2f} collision={c:<2} cari={w:.3f} us")
#untuk nyatet kondisi sebelum dan sesudah loker diperbesar

t = TabelUji()
with open(Path(__file__).parent / "data" / "data_paket.csv", newline="") as f:
    for r in csv.DictReader(f):
        t.insert(Paket(**r))
print(f"Akhir: {t.jumlah} data, M={t.ukuran}, collision={t.jumlah_collision()}")
#untuk tes masukin 150 paket

print("\n--- Tanpa resize vs dengan resize (ukuran awal sama: 11) ---")
with open(Path(__file__).parent / "data" / "data_paket.csv", newline="") as f:
    data = list(csv.DictReader(f))
for label, batas in (("Tanpa resize", float("inf")), ("Dengan resize", 0.75)):
    h = HashTable(batas_load=batas)
    for r in data:
        h.insert(Paket(**r))
    w = waktu_cari(h, [r["resi"] for r in data])
    print(f"{label:<13}: M={h.ukuran:<3} LF={h.load_factor():.2f} collision={h.jumlah_collision()} cari={w:.3f} us")
#untuk bandingin loker tetap 11 sama loker yang diperbesar

g = Graph()
jalur, urut = g.bfs("A", "F")
dfs_urut, induk = g.dfs("A")
jalur_dfs = g._jalur(induk, "F")
print("BFS kunjungan", urut, "| jalur", jalur, g.jarak(jalur), "m")
print("DFS kunjungan", dfs_urut, "| jalur", jalur_dfs, g.jarak(jalur_dfs), "m")
#untuk bandingin rute bfs sama dfs