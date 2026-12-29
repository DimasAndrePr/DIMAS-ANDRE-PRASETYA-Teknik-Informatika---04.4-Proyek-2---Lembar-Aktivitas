import json
from pathlib import Path
from struktur.antrean import Queue
DATA = json.loads((Path(__file__).parent.parent / "data" / "peta_kampus.json").read_text())
GEDUNG = DATA["gedung"]
#untuk ngambil data peta kampus dari file json

class Graph:
    def __init__(self):
        self.adj = {v: {} for v in GEDUNG}   # adjacency list
        for jenis in ("satu_arah", "dua_arah"):
            for a, b, bobot in DATA[jenis]:
                self.adj[a][b] = bobot
                if jenis == "dua_arah":
                    self.adj[b][a] = bobot
#untuk nyatet tiap gedung tersambung ke mana aja dan berapa meter

    def bfs(self, awal, tujuan):
        """Jalur dengan transit paling sedikit. Hasil: (jalur, urutan kunjungan)."""
        antrean, induk, urutan = Queue(), {awal: None}, []
        antrean.enqueue(awal)
        while not antrean.kosong():
            u = antrean.dequeue()
            urutan.append(u)
            if u == tujuan:
                break
            for v in sorted(self.adj[u]):
                if v not in induk:
                    induk[v] = u
                    antrean.enqueue(v)
        return self._jalur(induk, tujuan), urutan
#untuk nyari rute paling sedikit transit, cek tetangga terdekat dulu

    def dfs(self, awal):
        """Telusuri semua gedung terjangkau. Hasil: (urutan kunjungan, induk)."""
        urutan, induk = [], {awal: None}
        def jelajah(u):
            urutan.append(u)
            for v in sorted(self.adj[u]):
                if v not in induk:
                    induk[v] = u
                    jelajah(v)
        jelajah(awal)
        return urutan, induk
#untuk ngecek semua gedung yang bisa dicapai, masuk terus sampai buntu baru mundur  

    def _jalur(self, induk, tujuan):
        if tujuan not in induk:
            return []
        jalur = []
        while tujuan is not None:
            jalur.append(tujuan)
            tujuan = induk[tujuan]
        return jalur[::-1]
#untuk nyusun rute, ditelusuri mundur dari tujuan terus dibalik

    def jarak(self, jalur):
        return sum(self.adj[a][b] for a, b in zip(jalur, jalur[1:]))
#untuk ngitung total jarak rute dalam meter
