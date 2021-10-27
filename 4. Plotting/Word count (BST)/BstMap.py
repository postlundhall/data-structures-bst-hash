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
        """Create a node containing a key and a value at the first available
        BST tree position sorted by key.
        If the key is already available, the existing value is overwritten."""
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

    def to_string(self):
        """Convert a BST tree into a string containing all nodes of the tree
        sorted by key low-to-high.
        Each node is represented as a key-value pair: (key, value)"""
#d = {'5': 227260, '2': 308057, '1': 57308, '3': 382827, '9': 80374, '11': 26364, '4': 337384} #, '8': 116972, '7': 165677, '6': 186535, '12': 13205, '10': 49755, '14': 2825, '13': 7337, '15': 868, '17': 169, '16': 347, '20': 34, '24': 7, '19': 40, '34': 1, '25': 7, '18': 81, '23': 17, '22': 26, '32': 2, '29': 4, '26': 2, '38': 1, '48': 1, '21': 18, '28': 4, '43': 15, '31': 2, '44': 1, '59': 2, '27': 2}
#output: { (1,57308) (10,49755) (11,26364) (12,13205) (13,7337) (14,2825) (15,868) (16,347) (17,169) (19,40) (18,81) (2,308057) (20,34) (23,17) (22,26)
    # Gör enklare? Gå till vänster
        # Varför hamnar 11 på vänster sida av trädet?
        # JAG ÄR KORKAD. 11 HAMNAR PÅ VÄNSTER FÖR ATT VÄRDET ÄR EN STRING, FÖLJER INTE NUMERISK ORDNING <_>
        node = self
        #print(node, "NODE")

        if node.left is not None and node.right is not None:
            #left_tree = Node.to_string(node.left)
            #root = "(" + str(node.key) + "," + str(node.value) + ") "
            #right_tree = Node.to_string(node.right)
            #print(left_tree, "LEFT")
            #print(root, "ROOT")
            #print(right_tree, "RIGHT")
            return Node.to_string(node.left) + "(" + str(node.key) + "," + str(node.value) + ") " + Node.to_string(node.right)
        elif node.left is not None:
            return Node.to_string(node.left) + "(" + str(node.key) + "," + str(node.value) + ") "
        elif node.left is None and node.right is not None:
            return "(" + str(node.key) + "," + str(node.value) + ") " + Node.to_string(node.right)
        elif node.left is None:
            return "(" + str(node.key) + "," + str(node.value) + ") "
        
        # 


#        elif node.left is None and node.right is not None:
#            return "(" + node.key + "," + str(node.value) + ") " + Node.to_string(node.right)

#        elif node.right is not None:
#            return "(" + node.key + "," + str(node.value) + ") " + Node.to_string(node.right)



    def count(self):
        """Get the count of nodes in a BST tree."""
        node = self
        node_count = 0
        if node.left is None and node.right is None:
            node_count += 1
            return node_count

        if node.left is not None and node.right is not None:
            node_count = Node.count(node.left) + 1 + Node.count(node.right)
            return node_count

        if node.left is not None:
            node_count += 1 + Node.count(node.left)
            return node_count

        if node.right is not None:
            node_count += 1 + Node.count(node.right)
            return node_count

    def get(self, key):
        """Get the value associated with a key inside a BST tree."""
        node = self
        if key < node.key:
            if node.left is None:
                return None
            else:
                return Node.get(node.left, key)
        elif key > node.key:
            if node.right is None:
                return None
            else:
                return Node.get(node.right, key)     
        return node.value

    def max_depth(self):
        """Get the maximum depth level of a BST tree."""
        if self.key is None:
            depth = 0
            return depth
        else:
            l_depth = self.left.max_depth() if self.left else 0
            r_depth = self.right.max_depth() if self.right else 0
            depth = max(l_depth, r_depth) + 1
        return depth

    # We do a left-to-right in-order traversal of the tree
    # to get the key-value pairs sorted base on their keys
    def as_list(self, lst: Any = None):
        """Convert a BST tree into a list containing all nodes represented as
        tuples of key-value pairs (key, value). The tuples inside the list
        are sorted by key low-to-high."""
        node = self

        if node.left is not None and node.right is not None:
            lst = Node.as_list(node.left)
            lst += [(node.key, node.value)]
            lst += Node.as_list(node.right)
            return lst

        elif node.left is not None:
            return Node.as_list(node.left) + [(node.key, node.value)]

        elif node.left is None and node.right is not None:
            return [(node.key, node.value)] + Node.as_list(node.right)

        elif node.left is None:
            return [(node.key, node.value)]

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
