class Stack:

    def __init__(self):
        self.data = []

    def push(self, value):
        self.data.append(value)

    def pop(self):
        if self.isempty():
            raise ValueError('Stack is empty!')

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
print(s.pop())
s.push(10)
print(s.peek())
print(s.pop())
print(s.isempty())
