class Stack:

    def __init__(self):
        self.data = []

    def push(self, value):
        self.data.append(value)

    def pop(self):
        return self.data.pop()

    def clear(self):
        self.data.clear()

    def peek(self):
        return self.data[-1]

    def length(self):
        return len(self.data)

    def isempty(self):
        return len(self.data) == 0


s = Stack()
s.push(10)
print(s.peek())
print(s.pop())
print(s.isempty())
