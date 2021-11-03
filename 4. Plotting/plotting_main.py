import matplotlib.pyplot as plt
import BstMap as bst
import plotting as pl
from HashSet import HashSet

# Set relative file paths.
# Ensure that os.getcwd() is the directory where the files are placed.
path = pl.find_file_name("words_eng_news.txt")

# Build list from words in the text file.
lst = pl.read_file(path)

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

# Plot filled line, normal view.
plt.subplot(2, 1, 1)
plt.plot(x_val, y_val)
plt.fill_between(x_val, y_val, alpha=0.6)
plt.title('Number of words per length of word')
plt.xlabel('Word length')
plt.ylabel('Word count')
plt.autoscale

# Plot filled line, logarithmic view.
plt.subplot(2, 1, 2)
plt.plot(x_val, y_val)
plt.fill_between(x_val, y_val, alpha=0.6)
plt.title('Number of words per length of word, logarithmic view')
plt.xlabel('Word length')
plt.ylabel('Word count, logarithmic')
plt.yscale("log")

# Show plots
plt.tight_layout()
plt.show()

###############################################################################
# 4.2 Hash-based set: total added words vs unique words.

# Initialize first hash-based set bucket.
words = HashSet()
words.init()

# Build list from words in the text file.
word_list = pl.read_file(path)

# Count unique words using HashSet implementation
counter = 0
unique = 0
count_lst = []
unique_lst = []
for name in word_list:
    counter += 1
    words.add(name)
    unique = words.get_size()
    count_lst += [counter]
    unique_lst += [unique]

# Plot filled line
f2 = plt.figure()
plt.plot(count_lst, unique_lst, color="green")
plt.fill_between(count_lst, unique_lst, color="green", alpha=0.6)
plt.title('Number of unique words per added words')
plt.xlabel('Added words')
plt.ylabel('Unique words')
plt.autoscale

# Show plot
plt.tight_layout()
plt.show()
