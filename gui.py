import csv
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk

from modul_a.hash_table import HashTable, Paket
from modul_b.graph import GEDUNG, Graph
from struktur.antrean import Queue
from struktur.riwayat import RiwayatLog

# Palet warna modern yang nyaman di mata (Slate + Cobalt + Teal)
PALET = {
    "bg": "#F4F6F9",
    "card": "#FFFFFF",
    "border": "#E2E8F0",
    "header": "#0F172A",
    "header_sub": "#94A3B8",
    "text": "#0F172A",
    "muted": "#64748B",
    "primary": "#2563EB",
    "primary_hover": "#1D4ED8",
    "teal": "#0D9488",
    "danger": "#DC2626",
    "amber": "#D97706",
    "edge": "#94A3B8",
    "canvas_bg": "#F8FAFC",
    "row_alt": "#F8FAFC",
}

# Offset label nama gedung dalam satuan piksel (dx, dy) agar tidak tertimpa garis
LABEL_OFFSET = {
    "A": (0, 28),
    "B": (-16, 28),
    "C": (0, -26),
    "D": (0, -26),
    "E": (-54, -22),
    "F": (-52, -24),
    "G": (0, 28),
    "H": (0, 28),
    "I": (0, 28),
    "J": (42, 24),
    "K": (0, 28),
    "L": (0, 28),
    "M": (20, -26),
    "N": (0, -26),
}

# Posisi teks jarak sepanjang garis (0.0 - 1.0)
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
# Posisi skematik 14 gedung (diselaraskan dengan visual/gambar_graf.py)
POS = {
    "A": (0.2, 4.5),
    "B": (2.2, 4.5),
    "C": (3.2, 7.2),
    "D": (5.4, 7.8),
    "E": (5.8, 5.2),
    "H": (4.0, 2.2),
    "G": (7.2, 2.2),
    "F": (8.2, 5.2),
    "I": (9.4, 1.8),
    "J": (10.8, 4.3),
    "K": (12.2, 1.8),
    "L": (14.2, 1.8),
    "M": (11.2, 7.2),
    "N": (8.8, 8.2),
}


class CampusLogixGUI:
    """Antarmuka grafis interaktif CampusLogix tanpa mengubah modul inti."""

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("CampusLogix — Smart Campus Delivery (Kelompok 5)")
        self.root.geometry("1260x760")
        self.root.minsize(1080, 680)
        self.root.configure(bg=PALET["bg"])

        self.tabel = HashTable()
        self.graf = Graph()
        self.antrean = Queue()
        self.riwayat = RiwayatLog()
        self.jalur_aktif = []
        self.simpul_sorot = set()

        self._muat_csv()
        self._atur_gaya()
        self._bangun_ui()
        self._segarkan_semua()

    def _muat_csv(self):
        csv_path = Path(__file__).parent / "data" / "data_paket.csv"
        with open(csv_path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                r["berat"] = float(r["berat"])
                self.tabel.insert(Paket(**r))

    def _atur_gaya(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TNotebook", background=PALET["bg"], borderwidth=0)
        style.configure(
            "TNotebook.Tab",
            background="#E2E8F0",
            foreground=PALET["text"],
            padding=(14, 7),
            font=("Segoe UI", 10, "bold"),
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", PALET["card"])],
            foreground=[("selected", PALET["primary"])],
        )
        style.configure(
            "Treeview",
            background=PALET["card"],
            foreground=PALET["text"],
            fieldbackground=PALET["card"],
            rowheight=26,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Treeview.Heading",
            background="#EFF6FF",
            foreground=PALET["header"],
            font=("Segoe UI", 9, "bold"),
        )

    def _tombol(self, parent, teks, warna, perintah):
        btn = tk.Button(
            parent,
            text=teks,
            command=perintah,
            bg=warna,
            fg="#FFFFFF",
            activebackground=PALET["header"],
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            font=("Segoe UI", 9, "bold"),
            padx=12,
            pady=7,
        )
        return btn

    def _bangun_ui(self):
        # Header atas
        header = tk.Frame(self.root, bg=PALET["header"], pady=12, padx=18)
        header.pack(fill="x")

        kiri_hdr = tk.Frame(header, bg=PALET["header"])
        kiri_hdr.pack(side="left")
        tk.Label(
            kiri_hdr,
            text="CampusLogix",
            bg=PALET["header"],
            fg="#FFFFFF",
            font=("Segoe UI", 16, "bold"),
        ).pack(anchor="w")
        tk.Label(
            kiri_hdr,
            text="Manajemen Inventaris Paket & Optimasi Rute UIN Suska Riau • Kelompok 5",
            bg=PALET["header"],
            fg=PALET["header_sub"],
            font=("Segoe UI", 9),
        ).pack(anchor="w")

        # Kartu metrik live di kanan header
        kanan_hdr = tk.Frame(header, bg=PALET["header"])
        kanan_hdr.pack(side="right")
        self.var_metrik = {}
        for kunci, judul in (
            ("paket", "Paket Aktif"),
            ("kapasitas", "Kapasitas (M)"),
            ("lf", "Load Factor"),
            ("collision", "Collision"),
            ("antrean", "Antrean"),
        ):
            box = tk.Frame(kanan_hdr, bg="#1E293B", padx=12, pady=6)
            box.pack(side="left", padx=4)
            v = tk.StringVar(value="0")
            self.var_metrik[kunci] = v
            tk.Label(box, textvariable=v, bg="#1E293B", fg="#38BDF8", font=("Segoe UI", 12, "bold")).pack()
            tk.Label(box, text=judul, bg="#1E293B", fg=PALET["header_sub"], font=("Segoe UI", 8)).pack()

        # Konten utama (2 kolom)
        utama = tk.Frame(self.root, bg=PALET["bg"], padx=14, pady=12)
        utama.pack(fill="both", expand=True)

        panel_kiri = tk.Frame(utama, bg=PALET["bg"], width=360)
        panel_kiri.pack(side="left", fill="y", padx=(0, 12))
        panel_kiri.pack_propagate(False)

        panel_kanan = tk.Frame(utama, bg=PALET["bg"])
        panel_kanan.pack(side="right", fill="both", expand=True)

        self._bangun_panel_kiri(panel_kiri)
        self._bangun_panel_kanan(panel_kanan)

    def _kartu(self, parent, judul):
        frame = tk.Frame(
            parent,
            bg=PALET["card"],
            highlightbackground=PALET["border"],
            highlightthickness=1,
            padx=12,
            pady=10,
        )
        frame.pack(fill="x", pady=(0, 10))
        tk.Label(
            frame,
            text=judul,
            bg=PALET["card"],
            fg=PALET["header"],
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w", pady=(0, 6))
        return frame

    def _bangun_panel_kiri(self, parent):
        # 1. Lacak, Antre, Antar, Hapus
        c_aksi = self._kartu(parent, "Lacak & Proses Paket")
        tk.Label(c_aksi, text="Nomor Resi", bg=PALET["card"], fg=PALET["muted"], font=("Segoe UI", 8)).pack(anchor="w")
        self.ent_resi = tk.Entry(c_aksi, font=("Consolas", 10), relief="solid", bd=1)
        self.ent_resi.insert(0, "PKG-2026-5185")
        self.ent_resi.pack(fill="x", pady=(2, 8), ipady=4)

        baris_btn1 = tk.Frame(c_aksi, bg=PALET["card"])
        baris_btn1.pack(fill="x", pady=(0, 6))
        self._tombol(baris_btn1, "Lacak + Rute", PALET["primary"], self._aksi_lacak).pack(side="left", fill="x", expand=True, padx=(0, 4))
        self._tombol(baris_btn1, "Masuk Antrean", PALET["teal"], self._aksi_antre).pack(side="left", fill="x", expand=True, padx=(4, 0))

        baris_btn2 = tk.Frame(c_aksi, bg=PALET["card"])
        baris_btn2.pack(fill="x")
        self._tombol(baris_btn2, "Antar Berikutnya", PALET["amber"], self._aksi_antar).pack(side="left", fill="x", expand=True, padx=(0, 4))
        self._tombol(baris_btn2, "Hapus Paket", PALET["danger"], self._aksi_hapus).pack(side="left", fill="x", expand=True, padx=(4, 0))

        # 2. Tambah Paket Baru
        c_tambah = self._kartu(parent, "Tambah Paket Baru")
        self.ent_baru_resi = self._input_baris(c_tambah, "Resi Baru (misal PKG-2026-9999)")
        self.ent_kirim = self._input_baris(c_tambah, "Pengirim")
        self.ent_terima = self._input_baris(c_tambah, "Penerima")

        baris_tb = tk.Frame(c_tambah, bg=PALET["card"])
        baris_tb.pack(fill="x", pady=(0, 6))
        kol_tujuan = tk.Frame(baris_tb, bg=PALET["card"])
        kol_tujuan.pack(side="left", fill="x", expand=True, padx=(0, 6))
        tk.Label(kol_tujuan, text="Tujuan (B–N)", bg=PALET["card"], fg=PALET["muted"], font=("Segoe UI", 8)).pack(anchor="w")
        opsi = [f"{k} - {v}" for k, v in GEDUNG.items() if k != "A"]
        self.cmb_tujuan = ttk.Combobox(kol_tujuan, values=opsi, state="readonly", font=("Segoe UI", 9))
        self.cmb_tujuan.current(1)
        self.cmb_tujuan.pack(fill="x", pady=(2, 0))

        kol_berat = tk.Frame(baris_tb, bg=PALET["card"], width=85)
        kol_berat.pack(side="right")
        tk.Label(kol_berat, text="Berat (kg)", bg=PALET["card"], fg=PALET["muted"], font=("Segoe UI", 8)).pack(anchor="w")
        self.ent_berat = tk.Entry(kol_berat, font=("Segoe UI", 9), relief="solid", bd=1, width=10)
        self.ent_berat.insert(0, "2.5")
        self.ent_berat.pack(pady=(2, 0), ipady=3)

        self._tombol(c_tambah, "Simpan ke HashTable", PALET["primary"], self._aksi_tambah).pack(fill="x", pady=(4, 0))

        # 3. Info Hasil & Rute
        c_info = self._kartu(parent, "Informasi & Rute BFS/DFS")
        self.txt_info = tk.Text(
            c_info,
            height=9,
            bg="#F8FAFC",
            fg=PALET["text"],
            font=("Segoe UI", 9),
            relief="flat",
            wrap="word",
            padx=8,
            pady=6,
        )
        self.txt_info.pack(fill="both", expand=True)
        self._tulis_info("Pilih paket atau klik gedung di peta untuk melihat rute BFS atau jangkauan DFS.")

    def _input_baris(self, parent, label):
        tk.Label(parent, text=label, bg=PALET["card"], fg=PALET["muted"], font=("Segoe UI", 8)).pack(anchor="w")
        e = tk.Entry(parent, font=("Segoe UI", 9), relief="solid", bd=1)
        e.pack(fill="x", pady=(1, 5), ipady=3)
        return e

    def _bangun_panel_kanan(self, parent):
        nb = ttk.Notebook(parent)
        nb.pack(fill="both", expand=True)

        tab_peta = tk.Frame(nb, bg=PALET["card"])
        tab_paket = tk.Frame(nb, bg=PALET["card"])
        tab_log = tk.Frame(nb, bg=PALET["card"])
        nb.add(tab_peta, text="  Peta Graf Kampus  ")
        nb.add(tab_paket, text="  Daftar Paket (HashTable)  ")
        nb.add(tab_log, text="  Antrean & Riwayat  ")

        # Tab 1: Peta Graf Interaktif
        bar_peta = tk.Frame(tab_peta, bg=PALET["card"], padx=12, pady=8)
        bar_peta.pack(fill="x")
        tk.Label(
            bar_peta,
            text="Klik gedung mana saja untuk inspeksi DFS  |  Merah = satu arah, Abu-abu = dua arah, Teal = rute BFS aktif",
            bg=PALET["card"],
            fg=PALET["muted"],
            font=("Segoe UI", 8),
        ).pack(side="left")
        self._tombol(bar_peta, "Reset Sorotan", PALET["muted"], self._reset_peta).pack(side="right")

        self.canvas = tk.Canvas(tab_peta, bg=PALET["canvas_bg"], highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.canvas.bind("<Configure>", lambda _e: self._gambar_peta())

        # Tab 2: Daftar Paket
        bar_cari = tk.Frame(tab_paket, bg=PALET["card"], padx=12, pady=8)
        bar_cari.pack(fill="x")
        tk.Label(bar_cari, text="Filter resi/tujuan:", bg=PALET["card"], fg=PALET["muted"], font=("Segoe UI", 9)).pack(side="left")
        self.ent_filter = tk.Entry(bar_cari, font=("Segoe UI", 9), relief="solid", bd=1, width=26)
        self.ent_filter.pack(side="left", padx=8, ipady=3)
        self.ent_filter.bind("<KeyRelease>", lambda _e: self._isi_tabel_paket())

        kol = ("indeks", "resi", "pengirim", "penerima", "tujuan", "berat", "status")
        self.tree = ttk.Treeview(tab_paket, columns=kol, show="headings")
        for c, judul, w in (
            ("indeks", "Bucket", 65),
            ("resi", "Nomor Resi", 130),
            ("pengirim", "Pengirim", 95),
            ("penerima", "Penerima", 95),
            ("tujuan", "Gedung Tujuan", 200),
            ("berat", "Berat", 70),
            ("status", "Status", 110),
        ):
            self.tree.heading(c, text=judul)
            self.tree.column(c, width=w, anchor="w" if c in ("resi", "tujuan") else "center")
        scr = ttk.Scrollbar(tab_paket, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scr.set)
        self.tree.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=(0, 10))
        scr.pack(side="right", fill="y", padx=(0, 10), pady=(0, 10))
        self.tree.bind("<<TreeviewSelect>>", self._pilih_baris_paket)

        # Tab 3: Antrean & Riwayat
        bungkus_log = tk.Frame(tab_log, bg=PALET["card"], padx=12, pady=12)
        bungkus_log.pack(fill="both", expand=True)

        kiri_log = tk.Frame(bungkus_log, bg=PALET["card"])
        kiri_log.pack(side="left", fill="both", expand=True, padx=(0, 8))
        tk.Label(kiri_log, text="Antrean Pengiriman (Queue FIFO)", bg=PALET["card"], fg=PALET["header"], font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(0, 6))
        self.lst_antrean = tk.Listbox(kiri_log, font=("Consolas", 10), bg="#F8FAFC", fg=PALET["text"], relief="solid", bd=1)
        self.lst_antrean.pack(fill="both", expand=True)

        kanan_log = tk.Frame(bungkus_log, bg=PALET["card"])
        kanan_log.pack(side="right", fill="both", expand=True, padx=(8, 0))
        tk.Label(kanan_log, text="Riwayat Pengiriman (Linked List Head O(1))", bg=PALET["card"], fg=PALET["header"], font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(0, 6))
        self.lst_riwayat = tk.Listbox(kanan_log, font=("Segoe UI", 9), bg="#F8FAFC", fg=PALET["text"], relief="solid", bd=1)
        self.lst_riwayat.pack(fill="both", expand=True)

    def _tulis_info(self, teks):
        self.txt_info.configure(state="normal")
        self.txt_info.delete("1.0", "end")
        self.txt_info.insert("1.0", teks)
        self.txt_info.configure(state="disabled")

    def _segarkan_semua(self):
        self.var_metrik["paket"].set(str(self.tabel.jumlah))
        self.var_metrik["kapasitas"].set(str(self.tabel.ukuran))
        self.var_metrik["lf"].set(f"{self.tabel.load_factor():.2f}")
        self.var_metrik["collision"].set(str(self.tabel.jumlah_collision()))
        isi_antrean = list(self.antrean)
        self.var_metrik["antrean"].set(str(len(isi_antrean)))

        self._isi_tabel_paket()
        self.lst_antrean.delete(0, "end")
        for i, r in enumerate(isi_antrean, 1):
            self.lst_antrean.insert("end", f"{i}. {r}")

        self.lst_riwayat.delete(0, "end")
        for cat in self.riwayat:
            self.lst_riwayat.insert("end", f"• {cat}")

        self._gambar_peta()

    def _isi_tabel_paket(self):
        kata = self.ent_filter.get().strip().upper()
        for item in self.tree.get_children():
            self.tree.delete(item)
        for idx, head in enumerate(self.tabel.tabel):
            node = head
            while node is not None:
                pk = node.paket
                tujuan_teks = f"{pk.gedung_tujuan} - {GEDUNG[pk.gedung_tujuan]}"
                if not kata or kata in pk.resi or kata in tujuan_teks.upper():
                    self.tree.insert(
                        "",
                        "end",
                        values=(idx, pk.resi, pk.pengirim, pk.penerima, tujuan_teks, f"{pk.berat} kg", pk.status),
                    )
                node = node.next

    def _pilih_baris_paket(self, _event):
        sel = self.tree.selection()
        if not sel:
            return
        resi = self.tree.item(sel[0], "values")[1]
        self.ent_resi.delete(0, "end")
        self.ent_resi.insert(0, resi)
        self._aksi_lacak()

    def _ambil_resi_aktif(self):
        resi = self.ent_resi.get().strip().upper()
        p = self.tabel.search(resi)
        if p is None:
            messagebox.showwarning("Tidak Ditemukan", f"Paket '{resi}' tidak ada di HashTable.")
        return p

    def _rantai_bucket(self, indeks):
        daftar = []
        node = self.tabel.tabel[indeks]
        while node is not None:
            daftar.append(node.paket.resi)
            node = node.next
        daftar.append("None")
        return f"Bucket {indeks}: " + " -> ".join(daftar)

    def _aksi_lacak(self):
        p = self._ambil_resi_aktif()
        if not p:
            return
        indeks = self.tabel.hash(p.resi)
        jalur, _ = self.graf.bfs("A", p.gedung_tujuan)
        self.jalur_aktif = jalur
        self.simpul_sorot = set(jalur)
        transit = max(len(jalur) - 2, 0)
        jarak = self.graf.jarak(jalur)
        rute_teks = " -> ".join(GEDUNG[v] for v in jalur)
        self._tulis_info(
            f"Resi: {p.resi}\n"
            f"{self._rantai_bucket(indeks)}\n"
            f"Pengirim -> Penerima: {p.pengirim} -> {p.penerima}\n"
            f"Berat: {p.berat} kg | Status: {p.status}\n\n"
            f"Rute BFS: {rute_teks}\n"
            f"Transit: {transit} | Total Jarak: {jarak} m"
        )
        self._gambar_peta()

    def _aksi_antre(self):
        p = self._ambil_resi_aktif()
        if not p:
            return
        if p.status != "Diproses":
            messagebox.showinfo("Info", "Paket sudah berada dalam antrean.")
            return
        p.status = "Dalam antrean"
        self.antrean.enqueue(p.resi)
        self._tulis_info(f"Paket {p.resi} masuk antrean FIFO (tujuan: {GEDUNG[p.gedung_tujuan]}).")
        self._segarkan_semua()

    def _aksi_antar(self):
        resi = self.antrean.dequeue()
        while resi and self.tabel.search(resi) is None:
            resi = self.antrean.dequeue()
        if resi is None:
            messagebox.showinfo("Antrean Kosong", "Tidak ada paket di dalam antrean.")
            return
        p = self.tabel.search(resi)
        indeks = self.tabel.hash(resi)
        jalur, _ = self.graf.bfs("A", p.gedung_tujuan)
        self.jalur_aktif = jalur
        self.simpul_sorot = set(jalur)
        jarak = self.graf.jarak(jalur)
        self.tabel.delete(resi)
        isi = "kosong" if self.tabel.tabel[indeks] is None else "masih berisi paket lain"
        self.riwayat.tambah(f"{resi} selesai diantar ke {GEDUNG[p.gedung_tujuan]} ({jarak} m)")
        self._tulis_info(
            f"Berhasil mengantar {resi} ke {GEDUNG[p.gedung_tujuan]}.\n"
            f"Rute: {' -> '.join(GEDUNG[v] for v in jalur)} ({jarak} m)\n"
            f"Dihapus dari HashTable; bucket indeks {indeks} kini {isi}.\n"
            f"{self._rantai_bucket(indeks)}"
        )
        self._segarkan_semua()

    def _aksi_hapus(self):
        p = self._ambil_resi_aktif()
        if not p:
            return
        if not messagebox.askyesno(
            "Konfirmasi Hapus",
            f"Yakin ingin menghapus paket {p.resi} tujuan {GEDUNG[p.gedung_tujuan]}?",
        ):
            return
        indeks = self.tabel.hash(p.resi)
        self.tabel.delete(p.resi)
        self.riwayat.tambah(f"{p.resi} dibatalkan/dihapus")
        self.jalur_aktif = []
        self.simpul_sorot = set()
        self._tulis_info(
            f"Paket {p.resi} dihapus dari HashTable dan dicatat di riwayat.\n"
            f"{self._rantai_bucket(indeks)}"
        )
        self._segarkan_semua()

    def _aksi_tambah(self):
        resi = self.ent_baru_resi.get().strip().upper()
        kirim = self.ent_kirim.get().strip()
        terima = self.ent_terima.get().strip()
        tujuan = self.cmb_tujuan.get().split(" - ")[0].strip()
        if not resi:
            messagebox.showerror("Input Tidak Valid", "Nomor resi wajib diisi.")
            return
        if not kirim or not terima:
            messagebox.showerror("Input Tidak Valid", "Nama pengirim dan penerima wajib diisi.")
            return
        if tujuan == "A" or tujuan not in GEDUNG:
            messagebox.showerror("Input Tidak Valid", "Pilih gedung tujuan yang valid (B–N).")
            return
        try:
            berat = float(self.ent_berat.get().strip())
        except ValueError:
            messagebox.showerror("Input Tidak Valid", "Berat harus berupa angka.")
            return
        if berat <= 0:
            messagebox.showerror("Input Tidak Valid", "Berat harus lebih besar dari 0 kg.")
            return
        if not self.tabel.insert(Paket(resi, kirim, terima, tujuan, berat)):
            messagebox.showwarning("Duplikat", f"Resi {resi} sudah terdaftar di HashTable.")
            return
        indeks = self.tabel.hash(resi)
        self.ent_resi.delete(0, "end")
        self.ent_resi.insert(0, resi)
        self.ent_baru_resi.delete(0, "end")
        self.ent_kirim.delete(0, "end")
        self.ent_terima.delete(0, "end")
        self.ent_berat.delete(0, "end")
        self.ent_berat.insert(0, "2.5")
        self.cmb_tujuan.current(1)
        self._tulis_info(
            f"Paket {resi} tersimpan di HashTable.\n"
            f"{self._rantai_bucket(indeks)}"
        )
        self._segarkan_semua()

    def _inspeksi_dfs(self, awal):
        urutan, _ = self.graf.dfs(awal)
        self.jalur_aktif = []
        self.simpul_sorot = set(urutan)
        self._tulis_info(
            f"Inspeksi DFS dari {awal} ({GEDUNG[awal]}):\n"
            f"Terjangkau {len(urutan)}/14 gedung:\n"
            + " -> ".join(f"{v} ({GEDUNG[v]})" for v in urutan)
        )
        self._gambar_peta()

    def _reset_peta(self):
        self.jalur_aktif = []
        self.simpul_sorot = set()
        self._gambar_peta()

    def _gambar_peta(self):
        c = self.canvas
        c.delete("all")
        w, h = max(c.winfo_width(), 420), max(c.winfo_height(), 320)
        pad_x, pad_y = 75, 55
        min_x = min(x for x, _ in POS.values())
        max_x = max(x for x, _ in POS.values())
        min_y = min(y for _, y in POS.values())
        max_y = max(y for _, y in POS.values())
        span_x = max(max_x - min_x, 1.0)
        span_y = max(max_y - min_y, 1.0)

        def ke_px(x, y):
            px = pad_x + ((x - min_x) / span_x) * (w - 2 * pad_x)
            py = h - pad_y - ((y - min_y) / span_y) * (h - 2 * pad_y)
            return px, py

        r = 18
        pasangan_aktif = set(zip(self.jalur_aktif, self.jalur_aktif[1:]))

        for a in self.graf.adj:
            for b, bobot in self.graf.adj[a].items():
                dua = a in self.graf.adj[b]
                if dua and a > b:
                    continue
                arah_balik = dua and (b, a) in pasangan_aktif
                u, v = (b, a) if arah_balik else (a, b)
                x1, y1 = ke_px(*POS[u])
                x2, y2 = ke_px(*POS[v])
                aktif = (u, v) in pasangan_aktif
                warna = PALET["teal"] if aktif else (PALET["edge"] if dua else PALET["danger"])
                lebar = 3.6 if aktif else 1.8
                panah = tk.LAST if (not dua or aktif) else None

                dx, dy = x2 - x1, y2 - y1
                panjang = (dx * dx + dy * dy) ** 0.5 or 1.0
                ux, uy = dx / panjang, dy / panjang
                sx1, sy1 = x1 + ux * (r + 2), y1 + uy * (r + 2)
                sx2, sy2 = x2 - ux * (r + 2), y2 - uy * (r + 2)
                c.create_line(
                    sx1, sy1, sx2, sy2,
                    fill=warna, width=lebar, arrow=panah, arrowshape=(12, 15, 5),
                )

                t = GESER.get((a, b), GESER.get((b, a), 0.5))
                if arah_balik:
                    t = 1.0 - t
                mx, my = x1 + dx * t, y1 + dy * t
                c.create_rectangle(mx - 20, my - 9, mx + 20, my + 9, fill=PALET["canvas_bg"], outline="")
                c.create_text(
                    mx, my,
                    text=f"{bobot} m",
                    fill=PALET["header"] if aktif else PALET["muted"],
                    font=("Segoe UI", 8, "bold" if aktif else "normal"),
                )

        for v, pos in POS.items():
            px, py = ke_px(*pos)
            if v in self.simpul_sorot:
                isi = PALET["teal"] if v != "A" else PALET["danger"]
            else:
                isi = PALET["danger"] if v == "A" else PALET["primary"]
            tag = f"gedung_{v}"
            c.create_oval(px - r, py - r, px + r, py + r, fill=isi, outline="#FFFFFF", width=2, tags=tag)
            c.create_text(px, py, text=v, fill="#FFFFFF", font=("Segoe UI", 10, "bold"), tags=tag)

            lx, ly = LABEL_OFFSET.get(v, (0, 28))
            tx, ty = px + lx, py + ly
            lbl = GEDUNG[v]
            tw = max(len(lbl) * 3.4, 24)
            c.create_rectangle(tx - tw, ty - 9, tx + tw, ty + 9, fill=PALET["canvas_bg"], outline="")
            c.create_text(tx, ty, text=lbl, fill=PALET["text"], font=("Segoe UI", 8, "bold"))
            c.tag_bind(tag, "<Button-1>", lambda _e, kode=v: self._inspeksi_dfs(kode))


if __name__ == "__main__":
    root = tk.Tk()
    CampusLogixGUI(root)
    root.mainloop()
