# Task 1: BST for Logistics Hub Codes

class Node:
    def __init__(self, code):
        self.code = code
        self.left = None
        self.right = None


class HubBST:

    def __init__(self):
        self.root = None

    def insert(self, code):
        if self.root is None:
            self.root = Node(code)
        else:
            self._insert(self.root, code)

    def _insert(self, current, code):

        if code < current.code:
            if current.left is None:
                current.left = Node(code)
            else:
                self._insert(current.left, code)

        elif code > current.code:
            if current.right is None:
                current.right = Node(code)
            else:
                self._insert(current.right, code)

    def search(self, code):
        current = self.root

        while current:
            if current.code == code:
                return True
            elif code < current.code:
                current = current.left
            else:
                current = current.right

        return False

    # Height measured in number of edges
    def height(self, node):

        if node is None:
            return -1

        left_height = self.height(node.left)
        right_height = self.height(node.right)

        return 1 + max(left_height, right_height)

    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(node.code, end=" ")
            self.inorder(node.right)


# Main program
hub_codes = [50, 30, 70, 20, 40, 60, 80]

bst = HubBST()

for code in hub_codes:
    bst.insert(code)

print("INSERTED HUB CODES:", hub_codes)

print("\nINORDER TRAVERSAL:")
bst.inorder(bst.root)

print("\n\nSEARCH RESULTS:")
for code in [40, 80, 100]:
    print(code, "found:", bst.search(code))

print("\nTREE HEIGHT:")
print(bst.height(bst.root), "edges")


# Test sorted insertion order
print("\nSORTED INSERTION TEST")

sorted_bst = HubBST()

sorted_codes = [10, 20, 30, 40, 50, 60, 70]

for code in sorted_codes:
    sorted_bst.insert(code)

print("Sorted codes:", sorted_codes)
print("Height:", sorted_bst.height(sorted_bst.root), "edges")
