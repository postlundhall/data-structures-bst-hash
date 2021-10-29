import matplotlib.pyplot as plt
import BstMap as bst
import plotting as pl

# Set relative file paths.
# Ensure that os.getcwd() is the directory where the files are placed.
path = pl.find_file_name("words_eng_news.txt")

# Build list from words in the text file.
lst = pl.read_file(path)

# Build dictionary of key=word length, value=occurrence count
length_count = pl.word_len_occurrences(lst)
keys_values = length_count.items()
d = {int(key): int(value) for key, value in keys_values}

# Create binary search tree map.
map = bst.BstMap()
for k, v in d.items():
    map.put(k, v)

# Define x value to word length, y value to word length count.
x_pos = [i[0] for i in map.as_list()]
y_val = [i[1] for i in map.as_list()]

# Plot filled line, normal view.
plt.subplot(2, 1, 1)
plt.plot(x_pos, y_val)
plt.fill_between(x_pos, y_val, alpha=0.6)
plt.title('Number of words per length of word')
plt.xlabel('Word length')
plt.ylabel('Word count')
plt.autoscale

# Plot filled line, logarithmic view.
plt.subplot(2, 1, 2)
plt.plot(x_pos, y_val)
plt.fill_between(x_pos, y_val, alpha=0.6)
plt.title('Number of words per length of word, logarithmic view')
plt.xlabel('Word length')
plt.ylabel('Word count, logarithmic')
plt.yscale("log")

# Show plots
plt.tight_layout()
plt.show()
