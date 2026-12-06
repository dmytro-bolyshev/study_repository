class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        return self.items.pop()


class Queue:
    def __init__(self):
        self.items = []
    def enqueue(self, item):
        self.items.append(item)
    def dequeue(self):
        return self.items.pop(0)

s = Stack()
q = Queue()
for x in (10, 20, 30):
    s.push(x)
    q.enqueue(x)

print("Стек:", s.pop(), s.pop(), s.pop())
print("Черга:", q.dequeue(), q.dequeue(), q.dequeue())