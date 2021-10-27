left_tree = {('Freda', 55), (('Adama', 56), ('Cevea', 57)), ('Zoea', 54)}
right_tree = {('Ceve', 37), ('Zoe', 41), ('Fred', 44), ('Owen', 40), ('Adam', 27)}
a = "Ella"
b = 39
parent = a, b
pairs = {parent}.union(left_tree, right_tree)
pairs_sorted = set()
for t in pairs:
    if isinstance(t[0], str) is True:
        pairs_sorted.add(t)
    else:
        for tpl in t:
            pairs_sorted.add(tpl)
pairs_sorted = sorted(pairs_sorted, key=lambda tup: tup[0])
print(pairs)
print(pairs_sorted)

