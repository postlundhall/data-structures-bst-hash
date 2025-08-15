from data_structures.bst import bst_map as bst
from data_structures.hash import hash_set
from plotting import plotting as pl 
import matplotlib.pyplot as plt

# Set relative file paths.
# Ensure that os.getcwd() is the project directory.
path = pl.find_file_name("text_files", "words_eng_news.txt")

# Build list from words in the text file.
lst = pl.read_file(path)
print(lst[0:9]) # Print out 10 initial words in the console.

###############################################################################
# 4.1 BST-Map: word length vs word count.

# Build dictionary of key=word length, value=occurrence count
d = pl.word_len_occurrences(lst)

# Create binary search tree map.
map = bst.BstMap()
for k, v in d.items():
    map.put(k, v)

# Define x value to word length, y value to word length count.
x_val = [tup[0] for tup in map.as_list()]
y_val = [tup[1] for tup in map.as_list()]

# Create first figure for BST, using subplots
fig1 = plt.figure(figsize=(10, 8))

# Filled line plot, normal view.
plt.subplot(2, 1, 1)
plt.plot(x_val, y_val)
plt.fill_between(x_val, y_val, alpha=0.6)
plt.title('BST - Number of words per length of word')
plt.xlabel('Word length')
plt.ylabel('Word count')
plt.autoscale()

# Filled line plot, logarithmic view.
plt.subplot(2, 1, 2)
plt.plot(x_val, y_val)
plt.fill_between(x_val, y_val, alpha=0.6)
plt.title('BST - Number of words per length of word, logarithmic view')
plt.xlabel('Word length')
plt.ylabel('Word count, logarithmic')
plt.yscale("log")

plt.tight_layout()

###############################################################################
# 4.2 Hash-based set: total added words vs unique words.
# Initialize first hash-based set bucket.
words = hash_set.HashSet()
words.init()

# Count unique words using HashSet implementation
counter = 0
count_lst = []
unique_lst = []
for name in lst:
    counter += 1
    words.add(name)
    unique = words.get_size()
    count_lst += [counter]
    unique_lst += [unique]

# Create second figure for Hash-based set
fig2 = plt.figure(figsize=(8, 6))
plt.plot(count_lst, unique_lst, color="green")
plt.fill_between(count_lst, unique_lst, color="green", alpha=0.6)
plt.title('Hash - Number of unique words per added words')
plt.xlabel('Added words')
plt.ylabel('Unique words')
plt.autoscale()
plt.tight_layout()

# Show plots 
plt.show()
