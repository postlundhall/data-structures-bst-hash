import matplotlib.pyplot as plt
import pandas as pd
import BstMap as bst


def read_file(file_path):
    """ Reads a file and returns a list of strings containing each row
        in the ext file. """
    with open(file_path, 'r', encoding='utf-8') as file:
        as_list = file.read()
        as_list = as_list.replace("'", '')  # Remove quotaion marks
        as_list = as_list.replace(",", '')  # Remove commas
        lst = as_list.split()  # Returning each row
    return lst


def word_len_occurrences(lst):
    """ From a list of words (strings), get a dictionary of key-value pairs.\n
        Key = an integer representing word length of each word in the list.
        Value = an integer representing the key's amount of occurrences in the list.
        """
    dic = {}  # Start empty dictionary
    for f in lst:
        key = len(f)
        if key not in dic:  # First time the length appears
            dic[key] = 1
        else:
            dic[key] += 1  # Add for each appearance
    for key, count in dic.items():
        return dic


path = "words_eng_news.txt"

lst = read_file(path)
length_count = word_len_occurrences(lst)
keys_values = length_count.items()
d = {int(key): int(value) for key, value in keys_values}
print("TEST", d)


map = bst.BstMap()
for k, v in d.items():
    map.put(k, v)
print(map.to_string())
print("Size:", map.size())

print("\nGet(5):", map.get(5))
print("Get(7):", map.get(7))
print("Max depth:", map.max_depth())


print("\nSize:", map.size())
print("Max depth:", map.max_depth())
print("To_string: ", map.to_string())

lst = map.as_list()
print("\nList size and element type:", len(lst), type(lst[0]))
print("List content:", lst)

plt.title('Number of words per length of word')
plt.xlabel('Word length')
plt.ylabel('Word count')
x_pos = [i[0] for i in map.as_list()]
y_val = [i[1] for i in map.as_list()]

plt.bar(x_pos, y_val)
#for i in range(len(x_pos)):
#    plt.text(i, y_val[i], y_val[i], ha="center", va="bottom", rotation=90)
plt.yscale("log")
#plt.text(x_pos, y, str(y))
plt.show()