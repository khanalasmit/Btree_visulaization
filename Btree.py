import bisect
from graphviz import Digraph

class Node:
    def __init__(self, key=None):
        self.keys = []
        self.children = []
        self.parent = None
        if key is not None:
            self.keys.append(key)

class B_tree:
    def __init__(self, order):
        self.root = None
        self.order = order
        self.graph = Digraph(comment="B-Tree")
        self.count = 0
        self.edges = []

    def insert(self, key):
        self.count = 0
        self.edges = []
        self.graph = Digraph(comment="B-Tree")
        if self.root is None:
            self.root = Node(key)
            self.root.children = [None] * self.order
        else:
            if len(self.root.keys) == (self.order - 1):
                new_root = Node()
                new_root.children = [None] * self.order
                new_root.children[0] = self.root
                self.root.parent = new_root
                self._split_child(new_root, 0)
                self.root = new_root
            self._insert_non_full(self.root, key)

    def _insert_non_full(self, node, key):
        i = len(node.keys) - 1
        if self._is_leaf(node):
            bisect.insort(node.keys, key)
        else:
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1
            if node.children[i] and len(node.children[i].keys) == (self.order - 1):
                self._split_child(node, i)
                if key > node.keys[i]:
                    i += 1
            self._insert_non_full(node.children[i], key)

    def _split_child(self, parent, index):
        full_child = parent.children[index]
        new_child = Node()
        new_child.children = [None] * self.order
        mid = (self.order) // 2
        median_key = full_child.keys[mid]
        new_child.keys = full_child.keys[mid + 1:]
        full_child.keys = full_child.keys[:mid]
        if not self._is_leaf(full_child):
            children_to_move = len(full_child.children) - (mid + 1)
            if children_to_move > 0:
                new_child.children[:children_to_move] = full_child.children[mid + 1:]
                full_child.children = full_child.children[:mid + 1]
                for child in new_child.children:
                    if child:
                        child.parent = new_child
        new_child.parent = parent
        parent.keys.insert(index, median_key)
        parent.children.insert(index + 1, new_child)

    def delete(self, key):
        if self.root is None:
            return
        self._delete(self.root, key)
        if self.root and len(self.root.keys) == 0:
            if not self._is_leaf(self.root) and self.root.children[0]:
                self.root = self.root.children[0]
                self.root.parent = None
            else:
                self.root = None

    def _delete(self, node, key):
        if node is None:
            return
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        if i < len(node.keys) and key == node.keys[i]:
            if self._is_leaf(node):
                node.keys.pop(i)
            else:
                self._delete_internal_node(node, key, i)
        else:
            if self._is_leaf(node):
                return
            flag = (i == len(node.keys))
            if len(node.children[i].keys) < self._min_keys():
                self._fill_child(node, i)
            if flag and i > len(node.keys):
                self._delete(node.children[i - 1], key)
            else:
                self._delete(node.children[i], key)

    def _delete_internal_node(self, node, key, index):
        left_child = node.children[index]
        right_child = node.children[index + 1]
        if len(left_child.keys) >= self._min_keys():
            predecessor = self._get_predecessor(left_child)
            node.keys[index] = predecessor
            self._delete(left_child, predecessor)
        elif len(right_child.keys) >= self._min_keys():
            successor = self._get_successor(right_child)
            node.keys[index] = successor
            self._delete(right_child, successor)
        else:
            self._merge_children(node, index)
            self._delete(left_child, key)

    def _fill_child(self, node, index):
        if index != 0 and len(node.children[index - 1].keys) >= self._min_keys():
            self._borrow_from_left(node, index)
        elif index != len(node.children) - 1 and len(node.children[index + 1].keys) >= self._min_keys():
            self._borrow_from_right(node, index)
        else:
            if index != len(node.children) - 1:
                self._merge_children(node, index)
            else:
                self._merge_children(node, index - 1)

    def _borrow_from_left(self, node, index):
        child = node.children[index]
        left_sibling = node.children[index - 1]
        child.keys.insert(0, node.keys[index - 1])
        node.keys[index - 1] = left_sibling.keys.pop()
        if not self._is_leaf(child):
            child.children.insert(0, left_sibling.children.pop())
            if child.children[0]:
                child.children[0].parent = child

    def _borrow_from_right(self, node, index):
        child = node.children[index]
        right_sibling = node.children[index + 1]
        child.keys.append(node.keys[index])
        node.keys[index] = right_sibling.keys.pop(0)
        if not self._is_leaf(child):
            child.children.append(right_sibling.children.pop(0))
            if child.children[-1]:
                child.children[-1].parent = child

    def _merge_children(self, parent, idx):
        left = parent.children[idx]
        right = parent.children[idx + 1]
        left.keys.append(parent.keys[idx])
        left.keys.extend(right.keys)
        if not self._is_leaf(left):
            left.children.extend([child for child in right.children if child])
            for child in left.children:
                if child:
                    child.parent = left
        parent.keys.pop(idx)
        parent.children.pop(idx + 1)

    def _min_keys(self):
        return (self.order + 1) // 2 - 1

    def _is_leaf(self, node):
        return all(child is None for child in node.children)

    def _get_predecessor(self, node):
        while not self._is_leaf(node):
            for i in range(len(node.children) - 1, -1, -1):
                if node.children[i]:
                    node = node.children[i]
                    break
        return node.keys[-1]

    def _get_successor(self, node):
        while not self._is_leaf(node):
            for i in range(len(node.children)):
                if node.children[i]:
                    node = node.children[i]
                    break
        return node.keys[0]

    def display(self, node=None, level=0):
        if node is None:
            node = self.root
        if node:
            node_id = str(self.count)
            self.add_node(node_id, node.keys)
            for child in node.children:
                if child:
                    self.count += 1
                    child_id = str(self.count)
                    self.add_edge(node_id, child_id)
                    self.display(child, level + 1)

    def add_node(self, name, keys):
        label = " | ".join(str(key) for key in keys)
        self.graph.node(name, label=f" {label} ", shape="record")

    def add_edge(self, parent, child):
        self.graph.edge(parent, child)

    def render(self, filename="btree"):
        self.graph.render(filename, view=False, format="png")

if __name__ == "__main__":
    btree = B_tree(5)
    keys = [10, 20, 5, 6, 12, 30, 7, 17, 24, 36, 41, 57, 90,15,1,2,3,4,99,98,97,90,18,19,23,57,100,103,9,36,500]
    print("=== INSERTION ===")
    for key in keys:
        btree.insert(key)
        print(f"Inserted {key}")
    print("\nTREE STRUCTURE")
    btree.display()
    btree.render("btree_after_insert")