import csv, random
from pathlib import Path

random.seed(5)
nama = ["Andi", "Budi", "Citra", "Dewi", "Eka", "Fajar", "Gita", "Hadi", "Intan", "Joko"]
with open(Path(__file__).parent / "data_paket.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["resi", "pengirim", "penerima", "gedung_tujuan", "berat", "status"])
    for nomor in random.sample(range(1000, 10000), 150):
        w.writerow([f"PKG-2026-{nomor}", random.choice(nama), random.choice(nama),
                    random.choice("BCDEFGHIJKLMN"), round(random.uniform(0.2, 10), 1), "Diproses"])
