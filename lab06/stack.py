class Stack:
    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        self._require_items()
        return self._items.pop()

    def peek(self):
        self._require_items()
        return self._items[-1]

    def size(self):
        return len(self._items)

    def _require_items(self):
        if not self._items:
            raise IndexError("stack is empty")
