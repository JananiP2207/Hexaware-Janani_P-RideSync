#BST

# Binary Search Tree for E-Commerce Categories

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:

    def __init__(self):
        self.root = None

    # Insert a category
    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, current, value):
        if value < current.value:
            if current.left is None:
                current.left = Node(value)
            else:
                self._insert(current.left, value)

        elif value > current.value:
            if current.right is None:
                current.right = Node(value)
            else:
                self._insert(current.right, value)

    # Search for a category
    def search(self, value):
        current = self.root

        while current is not None:
            if current.value == value:
                return True
            elif value < current.value:
                current = current.left
            else:
                current = current.right

        return False

    # Inorder: Left, Root, Right
    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(node.value, end=" ")
            self.inorder(node.right)

    # Preorder: Root, Left, Right
    def preorder(self, node):
        if node:
            print(node.value, end=" ")
            self.preorder(node.left)
            self.preorder(node.right)

    # Postorder: Left, Right, Root
    def postorder(self, node):
        if node:
            self.postorder(node.left)
            self.postorder(node.right)
            print(node.value, end=" ")


# Main program
bst = BinarySearchTree()

categories = [
    "Electronics",
    "Fashion",
    "Books",
    "Home",
    "Mobiles",
    "Shoes",
    "Fiction",
    "Furniture",
    "Laptops",
    "Accessories",
    "Men",
    "Women",
    "Science",
    "Kitchen",
    "Gaming"
]

# Insert 15 categories
for category in categories:
    bst.insert(category)

print("PRODUCT CATEGORIES INSERTED:", len(categories))

print("\nINORDER TRAVERSAL:")
bst.inorder(bst.root)

print("\n\nPREORDER TRAVERSAL:")
bst.preorder(bst.root)

print("\n\nPOSTORDER TRAVERSAL:")
bst.postorder(bst.root)

# Search operation
search_category = "Mobiles"

print("\n\nSEARCH RESULT:")
if bst.search(search_category):
    print(search_category, "category found")
else:
    print(search_category, "category not found")

# Search for a missing category
print("\nSEARCH FOR MISSING CATEGORY:")
print("Furniture found:", bst.search("Furniture"))
print("Toys found:", bst.search("Toys"))
