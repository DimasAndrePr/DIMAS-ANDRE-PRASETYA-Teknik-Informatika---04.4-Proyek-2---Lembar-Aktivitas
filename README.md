# CampusLogix (Kelompok 5)

Jalankan dari folder ini:

    python main.py    # aplikasi
    python uji.py     # hasil load factor, collision, waktu, BFS/DFS

`data/buat_data.py` membuat ulang 150 data dummy (`data/data_paket.csv`).
Data graf UIN Suska Riau (14 gedung, 3 jalur satu arah & 17 jalur dua arah / 37 edge berarah) ada di `data/peta_kampus.json`.
Perubahan data paket tidak disimpan setelah program ditutup.

## Kompleksitas (V = vertex, E = edge berarah, n = paket)

| Proses | Terbaik | Rata-rata | Terburuk |
|---|---|---|---|
| Insert / Search / Delete | O(1) | O(1) | O(n) |
| Resize (rehash) | O(n + M) | O(n + M) | O(n + M) |
| BFS | O(1) | O(V + E) | O(V + E), ditambah pengurutan tetangga |
| DFS (seluruh graf) | O(V + E) | O(V + E) | O(V + E), ditambah pengurutan tetangga |

Memori: Hash Table O(M + n), adjacency list O(V + E), BFS/DFS O(V).
Adjacency list dipilih karena graf sparse: 37 edge berarah dari maksimal 182 (14 x 13).

## Struktur folder

    modul_a/   hash table (Modul A)
    modul_b/   graf, BFS, DFS (Modul B)
    struktur/  Queue (antrean) dan linked list (riwayat)
    data/      dataset paket dan peta graf kampus
    modul_c/   integrasi aplikasi dan menu (Modul C)
    visual/    script gambar dan visualisasi graf kampus
    main.py    menjalankan aplikasi
    uji.py     pengujian

Gambar graf: `visual/peta_graf_kampus.png`; buat ulang dengan `python visual/gambar_graf.py` (perlu matplotlib).
