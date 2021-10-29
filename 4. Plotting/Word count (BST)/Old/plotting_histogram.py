import matplotlib.pyplot as plt


def read_file(file_path):
    """ Reads a file and returns a list of strings containing each row
        in the ext file. """
    with open(file_path, 'r', encoding='utf-8') as file:
        as_list = file.read()
        as_list = as_list.replace("'", '')  # Remove quotaion marks
        as_list = as_list.replace(",", '')  # Remove commas
        lst = as_list.split()  # Returning each row
    return lst


def len_occurrences(lst):
    """From a list of words (strings), get a new list of word lengths
    represented as an integer, for each word in the word list."""
    len_lst = []
    for w in lst:
        len_lst.append(len(w))
    return len_lst


# Import words from external file, and append word lengths to a list.
word_lst = read_file("words_eng_news.txt")
word_len_lst = len_occurrences(word_lst)

# Create a histogram based on the list of word lengths.
plt.title('Number of words per word length')
plt.xlabel('Word length')
plt.ylabel('Word count')
x_val = [word_len for word_len in word_len_lst]
plt.hist(x_val, bins=7, edgecolor="black")
plt.yscale("log")
plt.show()
