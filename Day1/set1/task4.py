#Order Management Using Stack and Queue

from collections import deque
# PART 1: CUSTOM STACK IMPLEMENTATION

class Stack:

    def __init__(self):
        self.items = []

    # Add an element
    def push(self, item):
        self.items.append(item)

    # Remove the last element
    def pop(self):
        if not self.is_empty():
            return self.items.pop()
        return "Stack is empty"

    # View the last element
    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        return "Stack is empty"

    # Check whether stack is empty
    def is_empty(self):
        return len(self.items) == 0

# Testing Custom Stack

print("===== CUSTOM STACK =====")

undo_stack = Stack()

undo_stack.push("Edit Order 1001")
undo_stack.push("Edit Order 1002")
undo_stack.push("Edit Order 1003")

print("Last Edit:", undo_stack.peek())

print("Undo:", undo_stack.pop())
print("Undo:", undo_stack.pop())
print("Remaining Last Edit:", undo_stack.peek())

# PART 2: CUSTOM QUEUE IMPLEMENTATION

class Queue:

    def __init__(self):
        self.items = []

    # Add an order to the queue
    def enqueue(self, item):
        self.items.append(item)

    # Remove the first order
    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        return "Queue is empty"

    # View the first order
    def front(self):
        if not self.is_empty():
            return self.items[0]
        return "Queue is empty"

    # Check whether queue is empty
    def is_empty(self):
        return len(self.items) == 0

# Testing Custom Queue

print("\nCUSTOM QUEUE")

dispatch_queue = Queue()

dispatch_queue.enqueue("Order 1001")
dispatch_queue.enqueue("Order 1002")
dispatch_queue.enqueue("Order 1003")

print("Next Dispatch:", dispatch_queue.front())

print("Dispatched:", dispatch_queue.dequeue())
print("Dispatched:", dispatch_queue.dequeue())
print("Remaining First Order:", dispatch_queue.front())

# PART 3: BUILT-IN STACK IMPLEMENTATION

print("\nBUILT-IN STACK")

builtin_stack = []

builtin_stack.append("Edit Order 1001")
builtin_stack.append("Edit Order 1002")
builtin_stack.append("Edit Order 1003")

print("Undo:", builtin_stack.pop())
print("Undo:", builtin_stack.pop())

# PART 4: BUILT-IN QUEUE IMPLEMENTATION

print("\nBUILT-IN QUEUE")

builtin_queue = deque()

builtin_queue.append("Order 1001")
builtin_queue.append("Order 1002")
builtin_queue.append("Order 1003")

print("Dispatched:", builtin_queue.popleft())
print("Dispatched:", builtin_queue.popleft())

# PART 5: COMPLEXITY COMPARISON

print("\n===== COMPLEXITY COMPARISON =====")

print("Custom Stack Push: O(1) amortized")
print("Custom Stack Pop: O(1) amortized")

print("Custom Queue Enqueue: O(1) amortized")
print("Custom Queue Dequeue: O(n)")

print("Built-in Stack Push: O(1) amortized")
print("Built-in Stack Pop: O(1) amortized")

print("Built-in Queue Enqueue: O(1)")
print("Built-in Queue Dequeue: O(1)")