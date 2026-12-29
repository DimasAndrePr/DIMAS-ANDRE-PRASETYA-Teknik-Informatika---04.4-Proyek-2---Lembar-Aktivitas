class Paket:
    def __init__(self, resi, pengirim, penerima, gedung_tujuan, berat, status="Diproses"):
        self.resi = resi
        self.pengirim = pengirim
        self.penerima = penerima
        self.gedung_tujuan = gedung_tujuan
        self.berat = berat
        self.status = status
        #untuk ngumpulin semua data satu paket, nanti disimpan pakai insert

class Node:
    """Satu mata rantai linked list di dalam sebuah bucket."""
    def __init__(self, paket):
        self.paket = paket
        self.next = None
        #untuk wadah paket, biar bisa disambung kalau lokernya sama

class HashTable:
    def __init__(self, ukuran=11, batas_load=0.75):
        self.ukuran = ukuran
        self.batas_load = batas_load
        self.tabel = [None] * ukuran   # tiap slot = head linked list
        self.jumlah = 0
        #untuk nyiapin 11 loker kosong, kalau kepenuhan (lewat 75%) diperbesar

    def hash(self, resi):
        h = 0
        for huruf in resi:
            h = (h * 31 + ord(huruf)) % self.ukuran
        return h
        #untuk ngubah nomor resi jadi nomor loker (indeks)

    def search(self, resi):
        node = self.tabel[self.hash(resi)]
        while node is not None:
            if node.paket.resi == resi:
                return node.paket
            node = node.next
        return None
        #untuk nyari paket, langsung ke lokernya terus dicek satu-satu resinya

    def insert(self, paket):
        if self.search(paket.resi) is not None:
            return False               # resi harus unik
        self._sisipkan(Node(paket))
        self.jumlah += 1
        if self.load_factor() > self.batas_load:
            self._resize()
        return True
        #untuk nyimpan paket baru, resi nggak boleh dobel, kalau kepenuhan diperbesar

    def _sisipkan(self, node):
        indeks = self.hash(node.paket.resi)
        node.next = self.tabel[indeks]  # pasang di depan rantai
        self.tabel[indeks] = node
            #untuk masang paket ke lokernya, ditaruh paling depan rantai

    def delete(self, resi):
        indeks = self.hash(resi)
        sebelum = None
        node = self.tabel[indeks]
        while node is not None:
            if node.paket.resi == resi:
                if sebelum is None:
                    self.tabel[indeks] = node.next
                else:
                    sebelum.next = node.next
                self.jumlah -= 1
                return True
            sebelum = node
            node = node.next
        return False
        #untuk hapus paket, sambungan sebelumnya dilompatin ke yang berikutnya

    def load_factor(self):
        return self.jumlah / self.ukuran
        #untuk ngecek seberapa penuh lokernya

    def _resize(self):
        lama = self.tabel
        self.ukuran = self._prima_berikutnya(self.ukuran * 2)
        self.tabel = [None] * self.ukuran
        for node in lama:               # rehash SEMUA data
            while node is not None:
                lanjut = node.next
                self._sisipkan(node)
                node = lanjut
                    #untuk memperbesar loker, semua paket dihitung ulang nomornya

    @staticmethod
    def _prima_berikutnya(n):
        while any(n % i == 0 for i in range(2, int(n ** 0.5) + 1)):
            n += 1
        return n
        #untuk nyari angka prima buat ukuran loker baru

    def jumlah_collision(self):
        """Banyaknya data yang menumpang di bucket yang sudah berisi."""
        bucket_terisi = sum(1 for head in self.tabel if head is not None)
        return self.jumlah - bucket_terisi
        #untuk ngitung berapa paket yang numpang di loker yang sudah terisi
