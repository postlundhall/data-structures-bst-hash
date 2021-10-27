# Your task is to implement a map based on binary search trees.
# The BST based map is a linked implementation where each node
# has four fields (key, value, left-child, right-child).
# Code skeletons that we expect you to work from are available.
# Fill out the code fragments to complete the skeleton.
# You are not allowed to make changes to the method signatures in the skeletons
# You may add additional methods.
# The demo programs should work as outlined when your skeletons are completed.

from dataclasses import dataclass
from typing import Any

# The BstMap class is a binary search tree based implementation of
# a map (or dictionary). It works for any type of values and for
# all types keys that are comparable ==> we can compare keys using
# the operators < and >.


# The Node class is responsible for most of the work.
# Each call to the BstMap class is just delegated to the
# root node which starts a recursive sequence of calls to
# handle the request. Notice: All Node methods are recursive.
@dataclass
class Node:
    key: Any = None         # the key
    value: Any = None       # the value
    left: Any = None        # left child (a Node)
    right: Any = None       # right child (a Node)

    def put(self, key, value):
        if value < self.value:
            if self.left is None:
                self.left = Node(key, value)
            else:
                Node.put(self.left, key, value)
        elif value > self.value:
            if self.right is None:
                self.right = Node(key, value)
            else:
                Node.put(self.right, key, value)

    def put(self, key, value):
        if key == self.key:
            self.value = value
        elif key < self.key:
            if self.left is None:
                self.left = Node(key, value)
            else:
                Node.put(self.left, key, value)
        elif key > self.key:
            if self.right is None:
                self.right = Node(key, value)
            else:
                Node.put(self.right, key, value)

    def to_sorted_set(self):
        node = self
        parent = {(node.key, node.value)}

        if node.left is None and node.right is None:
            return parent

        if node.left is not None and node.right is not None:
            left_tree = Node.to_sorted_set(node.left)
            right_tree = Node.to_sorted_set(node.right)
            pairs = parent.union(left_tree, right_tree)
            pairs_sorted = set()
            for t in pairs:
                if isinstance(t[0], str) is True:
                    pairs_sorted.add(t)
                else:
                    for tpl in t:
                        pairs_sorted.add(tpl)
            pairs_sorted = sorted(pairs_sorted, key=lambda tup: tup[0])
            return pairs_sorted

        if node.left is not None:
            child = (Node.to_sorted_set(node.left))
            parent_child = parent.union(child)
            if isinstance(parent_child, set) is True:
                return parent_child
            else:
                return {parent_child}

        if node.right is not None:
            child = (Node.to_sorted_set(node.right))
            parent_child = parent.union(child)
            if isinstance(parent_child, set) is True:
                return parent_child
            else:
                return {parent_child}

    def to_string(self):
        sorted_set = Node.to_sorted_set(self)
        sorted_str = ""
        for t in sorted_set:
            s_count = 0
            for s in t:
                if s_count == 0:
                    sorted_str += "(" + str(s) + ","
                if s_count == 1:
                    sorted_str += str(s) + ") "
                s_count += 1
        return sorted_str

    def count(self):
        sorted_set = Node.to_sorted_set(self)
        count = len(sorted_set)
        return count

    def get(self, key):
        sorted_set = Node.to_sorted_set(self)
        for t in sorted_set:
            if t[0] == key:
                return t[1]

    def max_depth(self):
        if self.key is None:
            return 0
        else:
            l_depth = self.left.max_depth() if self.left else 0
            r_depth = self.right.max_depth() if self.right else 0
        return max(l_depth, r_depth) + 1

    # We do a left-to-right in-order traversal of the tree
    # to get the key-value pairs sorted base on their keys
    def as_list(self, lst: Any = None):
        node = self
        parent = {(node.key, node.value)}

        if node.left is None and node.right is None:
            return parent

        if node.left is not None and node.right is not None:
            left_tree = Node.as_list(node.left)
            right_tree = Node.as_list(node.right)
            pairs = parent.union(left_tree, right_tree)
            pairs_sorted = set()
            for t in pairs:
                if isinstance(t[0], str) is True:
                    pairs_sorted.add(t)
                else:
                    for tpl in t:
                        pairs_sorted.add(tpl)
            pairs_sorted = sorted(pairs_sorted, key=lambda tup: tup[0])
            return pairs_sorted

        if node.left is not None:
            child = (Node.as_list(node.left))
            parent_child = parent.union(child)
            if isinstance(parent_child, set) is True:
                return parent_child
            else:
                return {parent_child}

        if node.right is not None:
            child = (Node.as_list(node.right))
            parent_child = parent.union(child)
            if isinstance(parent_child, set) is True:
                return parent_child
            else:
                return {parent_child}


# The BstMap class is rather simple. It basically just takes care
# of the case when the map is empty. All other cases are delegated
# to the root node ==> the Node class.
#
# The class below is complete ==> not to be changed
@dataclass
class BstMap:
    root: Node = None

    # Adds a key-value pair to the map
    def put(self, key, value):
        if self.root is None:    # Empty, add first node
            self.root = Node(key, value, None, None)
        else:
            self.root.put(key, value)

    # Returns a string representation of all the key-value pairs
    def to_string(self):
        if self.root is None:     # Empty, return empty brackets
            return "{ }"
        else:
            res = "{ "
            res += self.root.to_string()
            res += "}"
            return res

    # Returns the current number of key-value pairs in the map
    def size(self):
        if self.root is None:
            return 0
        else:
            return self.root.count()

    # Returns the value for a given key. Returns None
    # if key doesn't exist (or map is empty)
    def get(self, key):
        if self.root is None:
            return None
        else:
            return self.root.get(key)

    # Returns the maximum tree depth. That is, the length
    # (counted in nodes) of the longest root-to-leaf path
    def max_depth(self):
        if self.root is None:
            return 0
        else:
            return self.root.max_depth()

    # Returns a sorted list of all key-value pairs in the map.
    # Each key-value pair is represented as a tuple and the
    # list is sorted on the keys ==> left-to-right in-order
    def as_list(self):
        lst = []
        if self.root is None:
            return lst
        else:
            return self.root.as_list(lst)
