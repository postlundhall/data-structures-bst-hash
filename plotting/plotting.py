import os
import sys


def read_file(file_path):
    """ Reads a file and returns a list of strings containing each row
        in the ext file. """
    print(file_path,"TESTTTTTT")
    with open(file_path, 'r', encoding='utf-8') as file:
        as_list = file.read()
        as_list = as_list.replace("'", '')  # Remove quotation marks
        as_list = as_list.replace(",", '')  # Remove commas
        word_lst = as_list.split()  # Returning each row
    return word_lst


def word_len_occurrences(word_lst):
    """ From a list of words (strings), get a dictionary of key-value pairs.\n
        Key = an integer representing word length of each word in the list.
        Value = an integer representing
        the key's amount of occurrences in the list. """
    dic = {}  # Start empty dictionary
    for word in word_lst:
        key = len(word)
        if key not in dic:  # First time the length appears
            dic[key] = 1
        else:
            dic[key] += 1  # Add for each appearance
    for key, count in dic.items():
        return dic


def find_file_name(subfolder, file_name):
    """ Check if file_name is found in the current working directory.\
        Otherwise terminate execution and return error message. """
    entries = os.scandir(os.getcwd()+"/"+subfolder)
    
    py_file_name = ""
    for entry in entries:
        if entry.is_file() is True and entry.name == file_name:
            py_file_name = entry.name
            return entry
    if py_file_name != file_name:
        return sys.exit(f"Error: {file_name} not found in current \
working directory {os.getcwd()}. Please update current \
working directory to the directory where the files are placed.")
