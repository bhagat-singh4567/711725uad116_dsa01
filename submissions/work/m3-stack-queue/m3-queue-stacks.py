class MyQueue:
    def __init__(self):
        self.inbox = []    # new items are pushed here
        self.outbox = []   # items leave from the top of this one

    def push(self, x):
        self.inbox.append(x)

    def _pour(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())

    def pop(self):
        self._pour()
        return self.outbox.pop()

    def peek(self):
        self._pour()
        return self.outbox[-1]

    def empty(self):
        return len(self.inbox) == 0 and len(self.outbox) == 0


q = MyQueue()
q.push(1)
q.push(2)
print(q.peek())   # 1
print(q.pop())    # 1
print(q.empty())  # False
