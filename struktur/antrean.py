class _Node:
    def __init__(self, data):
        self.data = data
        self.next = None
#untuk satu isi antrean, plus sambungan ke belakangnya

class Queue:
    """FIFO berbasis linked list."""
    def __init__(self):
        self.head = self.tail = None
#untuk antrean, yang masuk duluan keluar duluan

    def kosong(self):
        return self.head is None
#untuk ngecek antreannya kosong atau nggak

    def enqueue(self, data):
        node = _Node(data)
        if self.kosong():
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node
#untuk masukin data ke belakang antrean

    def dequeue(self):
        if self.kosong():
            return None
        data = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return data
#untuk ambil data paling depan antrean

    def __iter__(self):
        node = self.head
        while node:
            yield node.data
            node = node.next
#untuk baca isi antrean tanpa dihapus