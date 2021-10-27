parent = ('Ella', 39)
left_child = (('Adam', 27), ('Ceve', 37))
right_child = (('Owen', 40), (('Fred', 44), ('Zoe', 41)))

tuple_lst = {parent}
print(tuple_lst)
print(type(left_child[0][0]))
for t in left_child:
    if isinstance(t[0], str) is True:
        tuple_lst.add(t)
    else:
        for tpl in t:
            tuple_lst.add(tpl)

for t in right_child:
    if isinstance(t[0], str) is True:
        tuple_lst.add(t)
    else:
        for tpl in t:
            tuple_lst.add(tpl)

#for t in right_child:
#    tuple_lst.append(t)

print(tuple_lst)
print(len(tuple_lst))

#print(len(right_child[0][0]))
#print(len(right_child[0][0]))
#print(right_child[1][0])
#print(right_child[1][1])
