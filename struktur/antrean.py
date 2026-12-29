class _Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Queue:
    """FIFO berbasis linked list."""
    def __init__(self):
        self.head = self.tail = None

    def kosong(self):
        return self.head is None

    def enqueue(self, data):
        node = _Node(data)
        if self.kosong():
            self.head = self.tail = node
        else:
            self.tail.next = node
            self.tail = node

    def dequeue(self):
        if self.kosong():
            return None
        data = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        return data

    def __iter__(self):
        node = self.head
        while node:
            yield node.data
            node = node.next
