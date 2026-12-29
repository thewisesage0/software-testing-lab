class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def size(self):
        return len(self.items)

    def pop(self):
        if len(self.items) == 0:
            raise IndexError("stack is empty")
        return self.items.pop()

    def peek(self):
        if len(self.items) == 0:
            raise IndexError("stack is empty")
        return self.items[-1]
