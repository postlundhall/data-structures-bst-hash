# Your task is to implement a map based on binary search trees.
# The BST based map is a linked implementation where each node
# has four fields (key, value, left-child, right-child).
# Code skeletons that we expect you to work from are available.
# Fill out the code fragments to complete the skeleton.
# You are not allowed to make changes to the method signatures in the skeletons
# You may add additional methods.
# The demo programs should work as outlined when your skeletons are completed.

# from dataclasses import dataclass
import BstMap as bst

#d = {5: 227260, 2: 308057, 1: 57308, 3: 382827, 9: 80374, 11: 26364, 4: 337384, 8: 116972, 7: 165677, 6: 186535, 12: 13205, 10: 49755, 14: 2825, 13: 7337, 15: 868, 17: 169, 16: 347, 20: 34, 24: 7, 19: 40, 34: 1, 25: 7, 18: 81, 23: 17, 22: 26, 32: 2, 29: 4, 26: 2, 38: 1, 48: 1, 21: 18, 28: 4, 43: 15, 31: 2, 44: 1, 59: 2, 27: 2}
#d = {'5': 227260, '2': 308057, '1': 57308, '3': 382827, '9': 80374, '11': 26364, '4': 337384} #, '8': 116972, '7': 165677, '6': 186535, '12': 13205, '10': 49755, '14': 2825, '13': 7337, '15': 868, '17': 169, '16': 347, '20': 34, '24': 7, '19': 40, '34': 1, '25': 7, '18': 81, '23': 17, '22': 26, '32': 2, '29': 4, '26': 2, '38': 1, '48': 1, '21': 18, '28': 4, '43': 15, '31': 2, '44': 1, '59': 2, '27': 2}

# Program starts
# Add pairs
d = {"Ella": 39, "Owen": 40, "Fred": 44, "Zoe": 41, "Adam": 27, "Ceve": 37}
map = bst.BstMap()
for k, v in d.items():
    map.put(k, v)
print(map.to_string())        # { (1,57308) (10,49755) (11,26364) (12,13205) (13,7337) (14,2825) (15,868) (16,347) (17,169) (19,40) (18,81) (2,308057) (20,34) (23,17) (22,26)
print("Size:", map.size())    # 6

# Override existing values
print("\nOverride existing values")
#map.put("Zoe", 99)
#map.put("Ceve", 100)
print(map.to_string())       # { (Adam,27) (Ceve,100) (Ella,39) (Fred,44) (Owen,40) (Zoe,99) }

# get
#print("\nGet(Fred):", map.get("Fred"))    # 44
#print("Get(Jonas):", map.get("Jonas"))  # None
#print("Max depth:", map.max_depth())     # 3

# Check max_depth
#map.put("AA", 1)
#map.put("AAA", 2)
#map.put("AAAA", 3)
#map.put("AAAAA", 4)

print("\nSize:", map.size())              # 10
print("Max depth:", map.max_depth())    # 6
print("To_string: ", map.to_string())    # { (AA,1) (AAA,2) (AAAA,3) (AAAAA,4) (Adam,27) (Ceve,100) (Ella,39) (Fred,44) (Owen,40) (Zoe,99) }

# as_list
lst = map.as_list()
print("\nList size and element type:", len(lst), type(lst[0]))  # 10 <class 'tuple'>
print("List content:", lst)  # [('AA', 1), ('AAA', 2), ('AAAA', 3), ('AAAAA', 4), ('Adam', 27), ('Ceve', 100), ('Ella', 39), ('Fred', 44), ('Owen', 40), ('Zoe', 99)]
