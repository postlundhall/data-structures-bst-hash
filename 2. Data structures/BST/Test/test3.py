a = (('AAA', 2), (('AAAA', 3), ('AAAAA', 4)))

a_tup = tuple()
print(a_tup)
for t in a:
    if isinstance(t[0], str) is True:
        a_tup += t
    else:
        a_tup += t[0][0], t[0][1]
print(a_tup)