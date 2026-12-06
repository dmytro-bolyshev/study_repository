class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = node
        self.size += 1

    def pop(self):
        if self.head is None:
            raise IndexError("список порожній")
        if self.head.next is None:
            value = self.head.value
            self.head = None
        else:
            current = self.head
            while current.next.next is not None:
                current = current.next
            value = current.next.value
            current.next = None
        self.size -= 1
        return value

    def to_list(self):
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    def __len__(self):
        return self.size

    def __str__(self):
        parts = [str(v) for v in self.to_list()]
        return " -> ".join(parts + ["None"])

lst = LinkedList()
lst.append(10)
lst.append(20)
lst.append(30)

print(lst)
print("Довжина:", len(lst))
print("pop():", lst.pop())
print(lst.to_list())