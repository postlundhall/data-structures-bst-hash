## Introduction  
The project is a part of the course 1DV501/1DT901: 

This project addresses hashing and binary search trees, plotting, as well as group-work and git in a mutual programming job. Hashing and binary search tree functionality is implemented for processing text, then plotting resulting data.

The project is divided into five parts:
1. Counting unique words using Python's set and dictionary
2. Implementing two data structures suitable for working with words as data: 
		a) A hash based set
		b) A binary search tree (BST) based map 

3. Implementing the data structures for counting unique words, except this time without taking advantage of python's set and dictionary classes.
4. Generating word data from a) hash based set, b) BST, and present plots using matplotlib.

## Part 1: Count unique words 1
The program contains the following steps:
1) Read the files from the path using the function read_file(file_path), clean up unwanted signs, then return the content in the file in a list.

2) Count the number of words in the list using the function count_different(lst). The functions starts with filling a set with words from the list. Only unique words are added to the list. The number of words are counted and returned.
File "holy_grail" has 2442 unique words.
File "eng_news_100K-sentences" has 80565 unique words.

3) In order to implement the Top-10 part of the problem a new list was created with the ten most frequently 
used words having a length larger than 4 letters (source, see code).
	```python
	def over_four(lst):
  		over_four = []
  		for key in lst:
    		if len(key) > 4:
      			over_four.append(key)
  		return over_four
	```
4) Next step is counting the occurences of each word in the list. A dictionary is created using the function 
count_occurrences(lst) where each word is added and counted.

	```python
	def count_occurrences(lst):
    	dic = {}
    	for f in lst:
        	if f not in dic:
            	dic[f] = 1
        	else:
            	dic[f] += 1  
    	for f, count in dic.items():
        	return dic
	```

5) Dictionary converted list for sorting purposes. Thereafter, the list is sorted based on value and number of occurences. The sorting order is reversed to start with the highest value. The lists are named value_sorted1 and value_sorted2.

	```python
	dictionary1 = list(dictionary1.items())
	dictionary2 = list(dictionary2.items())

	# Making sorted lists from higher to lower.
	# value_sortedA = sorted(dictionary1, key=get_value, reverse=True)
	value_sorted1 = sorted(dictionary1, key=lambda tup: tup[1], reverse=True)
	value_sorted2 = sorted(dictionary2, key=lambda tup: tup[1], reverse=True)

	```

6) The result is then presented to the user using print(value_sorted1[0: 11]) and print(value_sorted2[0: 11]).

Table 1. A unique word count and the Top-10 lists for each of the two files.

	
|   | holy_grail |        | eng_news_100K-sentences |        | 
|:--|:----------:|:------:|:-----------------------:| ------:|
|1. | arthur     | 243    | their                   | 6145   |
|2. | launcelot  | 96     | about                   | 4608   |
|3. | galahad    | 76     | there                   | 4152   |
|4. | knight     | 75     | would                   | 3888   |
|5. | father     | 69     | people                  | 3846   |
|6. | bedevere   | 64     | which                   | 3577   |
|7. | knights    | 58     | after                   | 3042   |
|8. | robin      | 53     | first                   | 3040   |
|9. | right      | 51     | years                   | 3005   |
|10.| witch      | 41     | other                   | 2755   |
	         	
## Part 2: Implementing data structures  
Code skeletons with methods are provided as a starting point for creating 1) binary search tree based map, and 2) a hash-based set. The skeletons shall be completed so that the methods work and produce a desired result, as shown in example programs that follow along with the assignment. It is not allowed to make changes to the existing methods, but it is allowed to add methods to the sections that are not already complete.

### Binary search tree  
The binary search tree (BST) shall produce a map of a search tree, consisting of a suit of nodes in a linked implementation. Each node consists of a key-value pair, where the key corresponds to a word, and the value corresponds to a numeric value. In addition to the key-value pair, each node consists of information of its left and right child-nodes, and their respective content (including None for no content). 

![2.1 BST](https://github.com/postlundhall/data-structures-bst-hash/blob/main/report/bst.png "2.1 BST")


Primary methods include:  
	1. ``put()`` for adding a dictionary of key-value pair to the BST map. Additional rules of the tree include relational placements of key-values inside the BST map: The put function checks the key that is put into the ``put()`` function, and always works its way from the "root node" at the highest level of the map.  
	   - If the node at the top is empty, then the input is assumed as the root node.  
	   - For subsequent inputs, the function checks if the input key is lower or higher than the node's key. If it is lower, the key goes to the left child-node. If the key is higher, then the key goes to the right child-node.  
	   - If the child-node is empty, then the key-value pair is put into the child-node. If it is not empty, then the same comparison of input key value vs node key value is done for the child node, as the process repeats recursively until an available node is found according to the rule-set.  
	   - If the key is already present in the map, then only the value is overwritten.  
 	2. ``to_string()`` prints out the full BST map of key-value pairs as a string, sorted by key from low-to-high.  
    3. ``count()`` returns the count of key-value pairs in the BST map.  
    4. ``get()`` returns the value associated with a key inside a BST tree.  
    5. ``max_depth()`` returns the maximum depth level of a BST tree.  
	   - The depth level is determined by 1 + the maximum depth level of the left branch vs right branch.  
	   - The function then recurses the same statement 1 + the maximum depth level for each child-node, until no more child nodes are found.  
	   - If there is no child node, then depth 0 is returned for the respective branch.  
	   - If there are no key-value pairs in the BstMap, then the maximum depth level is set to 0.  
    6. ``as_list()`` returns the full BST map of key-value pairs as tuples inside a list, sorted by key from low-to-high.  

After a lot of iterations, the desired results were reproduced.

  ### Hash-based set
The hash-based set is built using a Python list to store the buckets where each bucket is another Python list. The initial bucket list size is 8 and rehashing (double the bucket list size) takes place when the number of elements equals the number of buckets. The code includes the following functions:
1. ``init()`` Creates the initial bucket with size 8.
2. ``get_hash()`` Gets the hash value for the word then returns it as an integer.  
3. ``rehash()`` Creates a copy of the bucket list and then clears the copied bucket. It then doubles the size of the bucket and adds all the words from the original bucket. 
4. ``add()`` This part adds words to bucket if it is not already added. If the word is not added it will be added by the ``append()`` function, and after that it also checks if the size of the bucket is equal to 8 (size of the first bucket). If it bucket is full, the ``rehash()`` function creates a new bucket.  
5. ``to_string()`` For every word added from ``set()``creates a string with space between every word.  
6. ``get size ()`` Returns the length of the bucket list.  
7. ``remove()`` This part simply remove words from the bucket and has the same function as ``add()`` and ``contains()``. Finding the word and looking if it is present in a bucket. If the suggested word is present in a bucket, then it is removed from the bucket before the new bucket is returned without the word.  
8. ``max_bucket_size()`` Check the max size of bucket.  
9. ``set()`` This is a function that returns a list from the words that only exist in the bucket list. If the word exist in the bucket list add the word to the list. 
10. ``contains()`` This part checks wether the word exist in bucket and if it does it returns True if not returns feasible
11. ``bucket_list_size()`` Returns the length of the bucket list 
## Part 3: Count unique words 2
This exercise repeats Part 1 but uses our own data structures, namely hash-based set and BST-map.

The first step for the Top-10 part of the problem was to read the file, using the same type of function as in previous exercises, returning a list. After that the list was iterated over-length, only picking out letters longer than 4 characters (as in excercise 1).

This list was then iterated again to get a new list with all the words and their respective amount of occurrences. 
This list was then put to the BST, BST returning a string.

To get the list based on the number of occurrences of a word, the following code was used, notice how k and v switched places:

```python
	def add_valuesorted_to_BST(d):
    	map = bst.BstMap()
    	for k, v in d:
        	map.put(v, k)
    	return map.to_string()T
```
This string was then changed to list, split at each empty space. Now we have a list with every word and its count (or rather
count,word). They are returned by the BST-map sorted by value from low to high. The list is split into empty spaces and lists with the ten most frequent occurrences can be created (going in the list from the back).

The number of unique words for the Holy Grail is still 2442 words and for eng_news_100K-sentences 80 565 words, same as
in excercise 1. The top-10 list is also exactly the same as in Table 1.

The max depth for BstMap having added all words from 'The holy grail' is 30 and from eng_news_100K_sentences it is 40.

In order to count how many unique words that are used in the two given texts files HashSet implementation were used.

For defining the max bucket size for hash table after having added all words in the large text files ``holy_grail`` and ``eng_news_100K-sentences`` this code was used:

```python
	def holy_bucket(lst):
    	for name in read_file(lst):
        	words.add(name)
    	print("\nMax bucket holy_grail:", words.max_bucket_size())
```
	
The results were that the max bucket size for HashSet is 5 in the Holy Grail text and the size for the news text file is 7.

The max depth for BstMap, after having added all the words in the two large word file is 30 for "The holy grail" and 40 for "eng_news_100K-sentences".

## Part 4: Plotting
Word-data derived from words in "eng_news_100K-sentences.txt"-file is to be presented as graphs on two different subtasks. 
### BST-map: word length vs word count
The words from the file shall be read and analyzed to build data (using BST-map) about: 1) The various word lengths contained in the file, 2) count of the amount of occurrences of each individual word length.

The process includes the following steps:

#### Data and BST-map generation
1. Read file to a word list.
In similar fashion to part#1, eng_news_100K-sentences.txt was read to a list containing all words in the file. 
2. Analyze the word list and build a dictionary of key-value pairs.
Using ``word_len_occurrences()`` function, the list's word lengths and their respective amount of occurrences was analyzed and iteratively built to a dictionary of key-count pairs. For each word in the word list, it is checked if the word is in the dictionary. If it is not in the dictionary, then word is added as key to the dictionary with count 1. If the word is already in the dictionary, then its count is increased by 1.
3. Execute BST-map's ``put()`` function to build a BST-matplotlib.
For each key (word length), value (count) in the items of dictionary, put the key and value into the map.  

#### Plotting  
4. Set x_val and y_val to a list of tuple positions 0 and 1 respectively, for each tuple in BST-map.  
Using the BST-map's ``as_list`` function we get the BST-map as a list of tuples, each tuple containing key (word length) in pos 0 of the tuple, and value (count) in pos 1 of the tuple.  
x_val is set to the key in pos 0 of the tuple, for each tuple in BST-map converted to a list, effectively appending each key to x_val list.
y_val is set to the value in pos 1 of the tuple, for each tuple in BST-map converted to a list, effectively appending each value to y_val list.  
5. Plot the x and y values using a filled line graphs.  
We plotted two subplots. The first shows normal, true relationships. The plot illustrates the correct values in accordance to the dictionary list and BST-map. The second shows a logarithmic view to highlight smaller changes in the values presented in the graph.  
Suitable titles and labels were added to the graph and its axes.  
![4.1 BST plots](http://puu.sh/ImnKV/7247a265df.png "4.1 BST plots")


### Hash-based set: unique words vs total added words
First, total added words and unique words were counted using HashSet implementation. The respective counts were represented as lists using this code:  
```python
	counter = 0
	count_lst = []
	unique_lst = []
	for name in word_list:
    	counter += 1
    	words.add(name)
    	unique = words.get_size()
    	count_lst += [counter]
    	unique_lst += [unique]
```
Thus we had our list of total added words, and our list of unique words for usage in the plotting.

#### Plotting  
In order to keep track of unique words while adding words to HashSet a plot "added words" vs "unique words" were presented. count_lst is put in as the x-variable in the plot, and unique_lst is put in as the y-variable in the plot. The graph is automatically adapted to the data within a logarithmic view.   

Suitable titles and labels were added to the graph and its axes.  
![4.2 Hash-based set](http://puu.sh/ImBTV/50da53d772.png "4.2 Hash-based set plots") 

The results were as expected for each unique word in accordance to added words data presented on the plot.
