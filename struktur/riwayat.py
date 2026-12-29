class _Catatan:
    def __init__(self, teks, berikut):
        self.teks = teks
        self.next = berikut
#untuk satu catatan, plus sambungan ke catatan yang lebih lama

class RiwayatLog:
    """Singly linked list; catatan terbaru ada di depan (head), tambah O(1)."""
    def __init__(self):
        self.head = None
        #untuk nyimpan riwayat pengiriman, yang terbaru paling atas

    def tambah(self, teks):
        self.head = _Catatan(teks, self.head)
    #untuk nambah catatan baru di paling depan

    def kosong(self):
        return self.head is None
    #untuk ngecek riwayatnya masih kosong atau nggak

    def __iter__(self):
        node = self.head
        while node:
            yield node.teks
            node = node.next
    #untuk baca semua catatan satu per satu
