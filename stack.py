class Node:
    def __init__(self, name, line):
        self.name = name
        self.line = line
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    def push(self, name, line):
        node = Node(name, line)
        node.next = self.top
        self.top = node

    def pop(self):
        if self.is_empty():
            return None
        node = self.top
        self.top = node.next
        return node

    def peek(self):
        return self.top

    def is_empty(self):
        return self.top is None