class _Catatan:
    def __init__(self, teks, berikut):
        self.teks = teks
        self.next = berikut

class RiwayatLog:
    """Singly linked list; catatan terbaru ada di depan (head), tambah O(1)."""
    def __init__(self):
        self.head = None

    def tambah(self, teks):
        self.head = _Catatan(teks, self.head)

    def kosong(self):
        return self.head is None

    def __iter__(self):
        node = self.head
        while node:
            yield node.teks
            node = node.next
