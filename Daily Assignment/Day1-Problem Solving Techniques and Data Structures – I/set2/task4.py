#Custom Queue and Stack

from collections import deque

# -------------------------------
# CUSTOM QUEUE - FIFO
# -------------------------------

class CustomQueue:
    def __init__(self):
        self.items = []

    def enqueue(self, transaction):
        self.items.append(transaction)

    def dequeue(self):
        if self.is_empty():
            return "Queue is empty"
        return self.items.pop(0)

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        print(self.items)


# -------------------------------
# CUSTOM STACK - LIFO
# -------------------------------

class CustomStack:
    def __init__(self):
        self.items = []

    def push(self, transaction):
        self.items.append(transaction)

    def pop(self):
        if self.is_empty():
            return "Stack is empty"
        return self.items.pop()

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        print(self.items)


# Sample banking transactions
transactions = [
    "Transaction 101",
    "Transaction 102",
    "Transaction 103"
]


# -------------------------------
# TEST CUSTOM QUEUE
# -------------------------------

print("CUSTOM QUEUE (FIFO)")

queue = CustomQueue()

for transaction in transactions:
    queue.enqueue(transaction)

print("Queue contents:")
queue.display()

print("Processed:", queue.dequeue())
print("Processed:", queue.dequeue())


# -------------------------------
# TEST CUSTOM STACK
# -------------------------------

print("\nCUSTOM STACK (LIFO)")

stack = CustomStack()

for transaction in transactions:
    stack.push(transaction)

print("Stack contents:")
stack.display()

print("Undo operation:", stack.pop())
print("Undo operation:", stack.pop())


# -------------------------------
# BUILT-IN QUEUE
# -------------------------------

print("\nBUILT-IN QUEUE (deque)")

builtin_queue = deque()

for transaction in transactions:
    builtin_queue.append(transaction)

print("Processed:", builtin_queue.popleft())
print("Processed:", builtin_queue.popleft())


# -------------------------------
# BUILT-IN STACK
# -------------------------------

print("\nBUILT-IN STACK (list)")

builtin_stack = []

for transaction in transactions:
    builtin_stack.append(transaction)

print("Undo operation:", builtin_stack.pop())
print("Undo operation:", builtin_stack.pop())
