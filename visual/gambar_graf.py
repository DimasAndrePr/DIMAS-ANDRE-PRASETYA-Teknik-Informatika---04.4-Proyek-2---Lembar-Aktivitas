import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from modul_b.graph import Graph, GEDUNG
#untuk nyiapin alat gambar sama ngambil data graf

# Posisi skematik (bukan koordinat GPS asli), disusun agar label rapi dan tidak bertumpuk
POS = {
    "A": (0.2, 4.5),   # Pos Gerbang UIN Suska
    "B": (2.2, 4.5),   # Klinik UIN Suska
    "C": (3.2, 7.2),   # Rektorat
    "D": (5.4, 7.8),   # PTIPD
    "E": (5.8, 5.2),   # Perpustakaan
    "H": (4.0, 2.2),   # PKM
    "G": (7.2, 2.2),   # Islamic Center
    "F": (8.2, 5.2),   # Masjid Al-Jami'ah
    "I": (9.4, 1.8),   # Fakultas Sains dan Teknologi
    "J": (10.8, 4.3),  # Fakultas Tarbiyah
    "K": (12.2, 1.8),  # Kantin FST
    "L": (14.2, 1.8),  # Asrama Putra
    "M": (11.2, 7.2),  # Fakultas Syariah dan Hukum
    "N": (8.8, 8.2),   # FEIS
}

# Offset label nama gedung (dx, dy)
LABEL_OFFSET = {
    "A": (0, -0.58),
    "B": (-0.25, -0.58),
    "C": (0, 0.48),
    "D": (0, 0.48),
    "E": (-0.95, 0.40),
    "F": (-0.90, 0.50),
    "G": (0, -0.58),
    "H": (0, -0.58),
    "I": (0, -0.58),
    "J": (0.65, -0.50),
    "K": (0, -0.58),
    "L": (0, -0.58),
    "M": (0.35, 0.48),
    "N": (0, 0.48),
}

# Posisi teks jarak (0.0 - 1.0 sepanjang garis)
GESER = {
    ("E", "F"): 0.50,
    ("E", "G"): 0.48,
    ("G", "F"): 0.52,
    ("I", "J"): 0.45,
    ("I", "K"): 0.50,
    ("J", "K"): 0.55,
    ("F", "J"): 0.50,
    ("F", "M"): 0.48,
    ("F", "N"): 0.55,
    ("B", "H"): 0.50,
    ("E", "H"): 0.50,
    ("J", "M"): 0.50,
    ("M", "N"): 0.50,
}
#untuk ngatur letak titik dan tulisan di gambar

g = Graph()
plt.figure(figsize=(16, 9.5))

for a in g.adj:
    for b, bobot in g.adj[a].items():
        dua = a in g.adj[b]
        if dua and a > b:
            continue
        plt.annotate(
            "",
            xy=POS[b],
            xytext=POS[a],
            arrowprops=dict(
                arrowstyle="-" if dua else "-|>",
                color="slategray" if dua else "crimson",
                shrinkA=16,
                shrinkB=16,
                lw=1.6,
            ),
            zorder=1,
        )
        (x1, y1), (x2, y2) = POS[a], POS[b]
        t = GESER.get((a, b), GESER.get((b, a), 0.5))
        plt.text(
            x1 + (x2 - x1) * t,
            y1 + (y2 - y1) * t,
            f"{bobot} m",
            fontsize=8.2,
            ha="center",
            va="center",
            bbox=dict(fc="white", ec="none", pad=1.2, alpha=0.95),
            zorder=2,
        )
#untuk gambar garis jalur sama jaraknya

for v, (x, y) in POS.items():
    warna = "firebrick" if v == "A" else "steelblue"
    plt.scatter(x, y, s=700, color=warna, zorder=3)
    plt.text(x, y, v, color="white", weight="bold", fontsize=11, ha="center", va="center", zorder=4)
    dx, dy = LABEL_OFFSET.get(v, (0, -0.55))
    plt.text(
        x + dx,
        y + dy,
        GEDUNG[v],
        fontsize=8.8,
        ha="center",
        va="center",
        fontweight="medium",
        bbox=dict(fc="white", ec="none", pad=1.0, alpha=0.88),
        zorder=4,
    )
#untuk gambar titik gedung sama namanya

plt.title(
    "Graf Kampus CampusLogix — UIN Suska Riau\n(14 Vertex, 3 Satu Arah & 17 Dua Arah / 37 Edge Berarah | Merah berpanah = satu arah, abu-abu = dua arah)",
    fontsize=12.5,
    fontweight="bold",
    pad=12,
)
plt.xlim(-1.0, 15.2)
plt.ylim(0.7, 9.3)
plt.axis("off")
plt.tight_layout()
plt.savefig(Path(__file__).resolve().parent / "peta_graf_kampus.png", dpi=170)
#untuk kasih judul terus disimpan jadi png