#Custom Queue and Stack

from collections import deque


# --------------------------------
# CUSTOM QUEUE - FIFO
# --------------------------------

class CustomQueue:

    def __init__(self):
        self.items = []

    def enqueue(self, patient):
        self.items.append(patient)

    def dequeue(self):
        if self.is_empty():
            return "Queue is empty"

        return self.items.pop(0)

    def is_empty(self):
        return len(self.items) == 0


# --------------------------------
# CUSTOM STACK - LIFO
# --------------------------------

class CustomStack:

    def __init__(self):
        self.items = []

    def push(self, appointment):
        self.items.append(appointment)

    def pop(self):
        if self.is_empty():
            return "Stack is empty"

        return self.items.pop()

    def is_empty(self):
        return len(self.items) == 0


# Sample patients
patients = [
    "Patient 101",
    "Patient 102",
    "Patient 103"
]


# --------------------------------
# TEST CUSTOM QUEUE
# --------------------------------

print("CUSTOM QUEUE (FIFO)")

queue = CustomQueue()

for patient in patients:
    queue.enqueue(patient)

print("Attending:", queue.dequeue())
print("Attending:", queue.dequeue())


# --------------------------------
# TEST CUSTOM STACK
# --------------------------------

print("\nCUSTOM STACK (LIFO)")

stack = CustomStack()

for appointment in patients:
    stack.push(appointment)

print("Undo:", stack.pop())
print("Undo:", stack.pop())


# --------------------------------
# BUILT-IN QUEUE
# --------------------------------

print("\nBUILT-IN QUEUE (deque)")

builtin_queue = deque()

for patient in patients:
    builtin_queue.append(patient)

print("Attending:", builtin_queue.popleft())
print("Attending:", builtin_queue.popleft())


# --------------------------------
# BUILT-IN STACK
# --------------------------------

print("\nBUILT-IN STACK (list)")

builtin_stack = []

for appointment in patients:
    builtin_stack.append(appointment)

print("Undo:", builtin_stack.pop())
print("Undo:", builtin_stack.pop())
