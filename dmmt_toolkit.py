# dmmt_toolkit.py
# Unit-4 Assignment
# Data Management Mini Toolkit


# ---------------- BST ----------------

class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self.insert_node(self.root, key)

    def insert_node(self, root, key):
        if root is None:
            return BSTNode(key)

        if key < root.key:
            root.left = self.insert_node(root.left, key)
        else:
            root.right = self.insert_node(root.right, key)

        return root

    def search(self, key):
        return self.search_node(self.root, key)

    def search_node(self, root, key):
        if root is None:
            return False

        if root.key == key:
            return True

        if key < root.key:
            return self.search_node(root.left, key)

        return self.search_node(root.right, key)

    def inorder(self):
        self.inorder_print(self.root)
        print()

    def inorder_print(self, root):
        if root:
            self.inorder_print(root.left)
            print(root.key, end=" ")
            self.inorder_print(root.right)

    def delete(self, key):
        self.root = self.delete_node(self.root, key)

    def delete_node(self, root, key):
        if root is None:
            return root

        if key < root.key:
            root.left = self.delete_node(root.left, key)

        elif key > root.key:
            root.right = self.delete_node(root.right, key)

        else:
            if root.left is None:
                return root.right

            elif root.right is None:
                return root.left

            temp = self.min_value(root.right)
            root.key = temp.key
            root.right = self.delete_node(root.right, temp.key)

        return root

    def min_value(self, node):
        current = node

        while current.left:
            current = current.left

        return current


# ---------------- Graph ----------------

class Graph:
    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, w):
        if u not in self.graph:
            self.graph[u] = []

        self.graph[u].append((v, w))

    def display(self):
        for node in self.graph:
            print(node, ":", self.graph[node])

    def bfs(self, start):
        visited = []
        queue = []

        visited.append(start)
        queue.append(start)

        while queue:
            node = queue.pop(0)
            print(node, end=" ")

            for neighbour, weight in self.graph.get(node, []):
                if neighbour not in visited:
                    visited.append(neighbour)
                    queue.append(neighbour)

        print()

    def dfs(self, start):
        visited = []
        self.dfs_visit(start, visited)
        print()

    def dfs_visit(self, node, visited):
        visited.append(node)
        print(node, end=" ")

        for neighbour, weight in self.graph.get(node, []):
            if neighbour not in visited:
                self.dfs_visit(neighbour, visited)


# ---------------- Hash Table ----------------

class HashTable:
    def __init__(self, size):
        self.size = size
        self.table = []

        for i in range(size):
            self.table.append([])

    def hash_function(self, key):
        return key % self.size

    def insert(self, key, value):
        index = self.hash_function(key)

        for item in self.table[index]:
            if item[0] == key:
                item[1] = value
                return

        self.table[index].append([key, value])

    def get(self, key):
        index = self.hash_function(key)

        for item in self.table[index]:
            if item[0] == key:
                return item[1]

        return "Not Found"

    def delete(self, key):
        index = self.hash_function(key)

        for item in self.table[index]:
            if item[0] == key:
                self.table[index].remove(item)
                return

    def display(self):
        for i in range(self.size):
            print(i, ":", self.table[i])


# ---------------- Main Program ----------------

if __name__ == "__main__":

    print("----- BST -----")

    bst = BST()

    values = [50, 30, 70, 20, 40, 60, 80]

    for val in values:
        bst.insert(val)

    print("Inorder Traversal:")
    bst.inorder()

    print("Search 20:", bst.search(20))
    print("Search 90:", bst.search(90))

    print("Delete leaf node 20")
    bst.delete(20)
    bst.inorder()

    bst.insert(65)

    print("Delete one child node 60")
    bst.delete(60)
    bst.inorder()

    print("Delete two children node 30")
    bst.delete(30)
    bst.inorder()

    print("\n----- Graph -----")

    g = Graph()

    g.add_edge("A", "B", 2)
    g.add_edge("A", "C", 4)
    g.add_edge("B", "D", 7)
    g.add_edge("B", "E", 3)
    g.add_edge("C", "E", 1)
    g.add_edge("D", "F", 5)
    g.add_edge("E", "D", 2)
    g.add_edge("E", "F", 6)
    g.add_edge("C", "F", 8)

    print("Adjacency List:")
    g.display()

    print("BFS from A:")
    g.bfs("A")

    print("DFS from A:")
    g.dfs("A")

    print("\n----- Hash Table -----")

    ht = HashTable(5)

    ht.insert(10, "Ten")
    ht.insert(15, "Fifteen")
    ht.insert(20, "Twenty")
    ht.insert(7, "Seven")
    ht.insert(12, "Twelve")

    ht.display()

    print("Get 10:", ht.get(10))
    print("Get 15:", ht.get(15))
    print("Get 7:", ht.get(7))

    print("Delete 15")
    ht.delete(15)

    ht.display()
