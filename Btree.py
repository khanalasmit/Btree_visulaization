import bisect
from graphviz import Digraph


#node for the btree
class Node:
    def __init__(self, key=None):
        self.keys = []
        self.children = []
        self.parent = None
        if key is not None:
            self.keys.append(key)


#Btree class

class B_tree:
    def __init__(self, order):
        self.root = None
        self.order = order
        self.graph = Digraph(comment="B-Tree")
        self.count=0
        self.edges=[]

    def insert(self, key):
        self.count=0
        self.edges=[]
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

        mid = (self.order - 1) // 2
        new_child.keys = full_child.keys[mid + 1:]
        median_key = full_child.keys[mid]
        full_child.keys = full_child.keys[:mid]

        if not self._is_leaf(full_child):
            new_child.children[:len(full_child.children) - (mid + 1)] = full_child.children[mid + 1:]
            full_child.children = full_child.children[:mid + 1]
            for child in new_child.children:
                if child:
                    child.parent = new_child

        new_child.parent = parent

        parent.keys.insert(index, median_key)
        # instead of insert (which grows list), replace next slot
        if index + 1 < len(parent.children):
            parent.children[index + 1] = new_child
        else:
            parent.children.append(new_child)
    def delete(self, key):
        self._delete(self.root, key)
        # Update root if it became empty
        if self.root and len(self.root.keys) == 0:
            if self.root.children and self.root.children[0]:
                self.root = self.root.children[0]
            else:
                self.root = None

    def _delete(self, node, key):
        if node is None:
            return

        if key in node.keys:
            idx = node.keys.index(key)
            if self._is_leaf(node):
                # Case 1: key in leaf → remove
                node.keys.pop(idx)
            else:
                # Case 2: key in internal node
                left_child = node.children[idx]
                right_child = node.children[idx+1]

                if left_child and len(left_child.keys) >= (self.order // 2):
                    # Replace with predecessor
                    pred = self._get_predecessor(left_child)
                    node.keys[idx] = pred
                    self._delete(left_child, pred)
                elif right_child and len(right_child.keys) >= (self.order // 2):
                    # Replace with successor
                    succ = self._get_successor(right_child)
                    node.keys[idx] = succ
                    self._delete(right_child, succ)
                else:
                    # Merge left and right child
                    self._merge_children(node, idx)
                    self._delete(left_child, key)
        else:
            # Key not in this node, go down to correct child
            i = 0
            while i < len(node.keys) and key > node.keys[i]:
                i += 1
            child = node.children[i]
            if child is None:
                return
            if len(child.keys) < (self.order // 2):
                self._fill(node, i)  # borrow or merge
            self._delete(node.children[i], key)

    def _is_leaf(self, node):
        return all(child is None for child in node.children)

    def display(self, node=None, level=0):
        if node is None:
            node = self.root
        if node:
            # Add the node itself
            node_id = str(self.count)
            self.add_node(node_id, node.keys)

            # Iterate through children
            for child in node.children:
                if child:
                    self.count += 1
                    child_id = str(self.count)
                    # Add edge from current node to child
                    self.add_edge(node_id, child_id)
                    # Recursively display child
                    self.display(child, level + 1)
    def _get_predecessor(self, node):
        while not self._is_leaf(node):
            node = node.children[-1]
        return node.keys[-1]

    def _get_successor(self, node):
        while not self._is_leaf(node):
            node = node.children[0]
        return node.keys[0]

    def _merge_children(self, parent, idx):
        left = parent.children[idx]
        right = parent.children[idx+1]
        left.keys.append(parent.keys[idx])
        left.keys.extend(right.keys)
        left.children.extend(right.children)
        for child in right.children:
            if child:
                child.parent = left
        parent.keys.pop(idx)
        parent.children.pop(idx+1)


    def add_node(self, name, keys):
        label = " | ".join(str(key) for key in keys)
    # Wrap with single curly braces for one row
        self.graph.node(name, label=f" {label} ", shape="record")

    
    def add_edge(self, parent, child):
        self.graph.edge(parent, child)
    
    def render(self, filename="btree"):
        self.graph.render(filename, view=False, format="png")
        
        
        
        
        
        
        
        
        
if __name__ == "__main__":
    btree = B_tree(5)
    keys = [10, 20, 5, 6, 12, 30, 7, 17,24,36,41,57,90]
    for key in keys:
        btree.insert(key)
        print(f"Inserted {key}:")
        btree.display()
        print()
    btree.render("btree")
