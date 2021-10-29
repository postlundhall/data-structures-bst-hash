import matplotlib.pyplot as plt
import os
import BstMap as bst


def read_file(file_path):
    """ Reads a file and returns a list of strings containing each row
        in the ext file. """
    with open(file_path, 'r', encoding='utf-8') as file:
        as_list = file.read()
        as_list = as_list.replace("'", '')  # Remove quotaion marks
        as_list = as_list.replace(",", '')  # Remove commas
        lst = as_list.split()  # Returning each row
    print(type(lst))
    return lst


def len_occurrences(lst):
    """From a list of words (strings), get a new list of word lengths
    represented as an integer, for each word in the word list."""
    len_lst = []
    for w in lst:
        len_lst.append(len(w))
    return len_lst


path = "words_eng_news.txt"

word_lst = read_file(path)
word_len_lst = len_occurrences(word_lst)

plt.title('Number of words per word length')
plt.xlabel('Word length')
plt.ylabel('Word count')
x_val = [word_len for word_len in word_len_lst]
plt.hist(x_val, bins=7, edgecolor="black")
#for i in range(len(x_pos)):
#    plt.text(i, y_val[i], y_val[i], ha="center", va="bottom", rotation=90)
plt.yscale("log")
#plt.text(x_pos, y, str(y))
plt.show()