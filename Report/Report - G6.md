# Mini-project report 
Members:  Anastasiia Andriievska, Eskil Fredriksson, Gustav Lönnblad, Patrik Östlund Hall [Group 6]

Program: Mini-Project 

Course: 1DV501 

Date of submission: 2021-11-03

## Introduction  
The project is a part of the course 1DV501/1DT901: 

"Introduction to programming" at Linnaeus University, Sweden

This project is about understanding hashing and binary search trees, as well as learning how to work in a group on a mutual programming job. The VG parts of the project are related to time measurements and plotting using matplotlib (we elected not to opt for part 5 which comprised time measurements). A core part of the cooperation is using gitlab and exploring its possibilities and benefits.

The project is divided into five parts:
1. Count unique words using Python's set and dictionary
2. Implement two data structures suitable for working with words as data: 

		a) A hash based set

		b) A binary search tree (BST) based map 

3. Use your two data structures to repeat Part 1, except without taking advantage of python's set and dictionary classes.
4. Generate word data from hash based set+BST and present it as plots using matplotlib.

## Part 1: Count unique words 1
The program contains the following steps:
1) Read the files from the path using the function read_file(file_path). Do some clean up of unwanted signs, then return the content in the file in a list.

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
4) Next step is to count occurences of each word in the list. A dictionary is created using the function 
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

5) Change dictionary to list to be able to sort it. Thereafter the list is sorted based on value and number of occurences. The sorting order is reversed to start with the highest value. The lists are named value_sorted1 and value_sorted2.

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
The binary search tree (BST) shall a map of a search tree, consisting of a suit of nodes in a linked implementation. Each node consists of a key-value pair, where the key corresponds to a word, and the value corresponds to a numeric value. In addition to the key-value pair, each node consists of information of its left and right child-nodes, and their respective content (including None for no content). 

![2.1 BST](http://puu.sh/ImRdg/9b49129c0f.png "2.1 BST")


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

## Project conclusions and lessons learned

### Technical issues 

#### Part 1 Count unique words
Major challange was to get the word count correct. There should be around 80 000 unique words and when first running the
programme the result was about 167 000 unique words. Had to return to excersice 6 under assignment 3 to experiment with 
what kind of characters that should be taken away in the file. After some trial and error we returned a list with 80 565 unique
words that could be used in the excercise. 

#### Part 2.1 BST
The majority of the time went down into attempting to figure out how to build the string and list in the desired order. Probably 10-20 variants of to_string and as_list solutions to produce the desired order (Adam,27) (Ceve,37) (Ella,39) (Fred,44) (Owen,40) (Zoe,41). Besides, it seemed easy enough to apply ``sorted()`` on the ``as_list()`` function, but this was of course not allowed within the requirements framework.  
 
A big part of the challenge with reproducing the order laid in negligence in the possibility of applying less than (<) and greater than (>) to alphabetical strings. Because of the negligence in this possibility, basing the ``put()`` function’s if statements on key (string) rather than value (numeric) did not at all appear feasible when initially writing the code. Not until these 10-20 variants were tried and effectively playing an elimination game did it appear clearly that the nodes actually needed to be rephrased alphabetically rather than by numeric value. Even then it seemed strange that python could interpret an argument such as “elif key < self.key:” which compares two strings. But nevertheless, a very good thing since it enabled the finalization of the program.  

Something else that was tricky was finding the right variable formulations and return statements so that accumulative lists were not built inside of lists, or accumulative tuples built within lists/tuples.

#### Part 2.2 Hash-based set
- The hardest part was to get all the function to work with eachother. The add function were the most time consuming part, it refused to work for a long time. 

- Learned lessons from this part was that even if something look easy to handle it might take much longer then expected. Even If I started rightaway with this part it took much longer then expected. 
- This task would have been improved if there was more planning before start coding. To make simple functions was not much of a problem but to combine them was more tricky. 

#### Part 3
The major task in part 3 that took most time was to figure out how to get out a list with top 10 most frequently used words. 
Many trials and errors were done, but BST always wanted to give results in alfabetical order. After, what now in hindsight
feels like unnecessarily long time for a very simple solution, much thinking and some sleep just changing place on key and
value when adding the list to the BST made the trick.

This task could probably improve a lot if there were better planning before starting to code. It was easy to go directly in to 
coding, messing things around and then have to start again with a clearer structure.

#### Part 4.1 BST-map: word length vs word count
The biggest time-sink in this task was attempting to create a histogram while using two pieces of data (x=word length, y=amount of occurrences) from BST-map. Pyplot’s .hist plot allows only one data input, which is inconsistent with the design of the task. The question then was if there was another feasible method of reproducing the features of a histogram, while taking use of the BST-map’s two pieces of data (x=word length, y=amount of occurrences). “Binning” some of the x-values is necessary, while tying the corresponding y-values to that bin. There were some hints on the internet but nothing that seemed quite feasible or simple enough. The solution seemed more complicated than it should be.  
 
Fortunately, after consulting with the project supervisor, a plot of choice seemed to best illustrate the data was allowed. Scouring the internet for feasible solutions probably wasn’t the cheapest way forward in terms of effort, as to bouncing the question to project supervisor. On the other hand, there was an opportunity to learn something.  

Another problem we had was that some of the x-values did not fall in proper order. After a lot of double checking and testing of the BstMap functions, the problem didn’t seem to be reproducible. Unfortunately, the issue was that the map in plotting_main.py was built on numbers in <ins>strings</ins>. Funny how we expected strings to be respect the same order as numbers!
#### Part 4.2 Hash-based set: unique words vs total added words

It was found complicated to understand what type of plot it should be. After communication with the teacher and colleagues it was understood what it means with 'Keep track of unique words while adding words to your HashSet'. Moreover, there were issues with creating a list from HashSet. All group members supported with the task. Understanding of HashSet as well as plotting via Matplotlib was gained.

We had some issues with Matplotlib that didn't want to work. Since earlier there were an error message regarding Anaconda every time
starting VScode. This had been ignored since it seemed to work anyway. Found some information regarding this error message
on Stackoverflow and after adding extra search paths under advanced settings the error message dissapeared and at the same
time Matplotlib started working. Not clear on what the connection is between the error message and Matplotlib.

### Project issues
#### Organization
Out team found each other on Slack the same day the Mini-Project time began. The next day after the first meeting with tutorial supervisor Fredrik Ahlgren on the 20th of October we had a meeting regarding the organisation of work. We decided to separate tasks and one-two persons have focused on one task and then after finishing continue with a new task. We have daily meetings to give status updates via Slack. Additionally, we had video meetings via Slack 3-4 times per week.

#### Task contributions  

| # | Category     | Activity                              | Main contributor | Co-contributor       |
|:--|:-------------|:--------------------------------------|:-----------------|:---------------------|
|1. | Project      | Start-up                              | Patrik           |                      |
|2. | Project      | Overall planning                      | Patrik           | Group  |
|3. | Quality      | Checking                              | Patrik           | Eskil  |
|4. | Coding       | 1. Count unique words                 | Eskil            | Anastasiia  |
|5. | Coding       | 2.1 BST-map                           | Patrik           | Eskil  |
|6. | Coding       | 2.2 Hash-based set                    | Gustav           | Eskil  |
|7. | Coding       | 3.1 Task 1 with BST                   | Eskil            |   |
|8. | Coding       | 3.1 Task 1 with hash-based set        | Gustav           |   |
|9. | Coding       | 3.3 Task 1 with hash-based set        | Gustav           | Eskil  |
|10. | Coding       | 4.1 Word len vs word count            | Patrik           | Eskil  |
|11.| Coding       | 4.2 Unique words vs total added words | Anastasiia       | Eskil, Patrik  |
|12.| Report       | Introduction                          | Anastasiia       | Group  |
|13.| Report       | 1. Count unique words                 | Anastasiia       | Eskil  |
|14.| Report       | 2.1 BST-map                           | Patrik           |   |
|15.| Report       | 2.2 Hash-based set                    | Gustav           |   |
|16.| Report       | 3.1 Task 1 with BST                   | Eskil            | Anastasiia  |
|17.| Report       | 3.2 Task 1 with hash-based set        | Eskil            | Anastasiia  |
|18.| Report       | 4.1 Word len vs word count            | Patrik           |   |
|19.| Report       | 4.2 Unique words vs total added words | Anastasiia        |   |
|20.| Report       | General finalizing chapters           | Anastasiia, Eskil, Gustav, Patrik |
|21.| Presentation | Individual preparation of presentation| Anastasiia, Eskil, Gustav, Patrik |


#### Estimated weekly time spent  
 - Anastasiia: ~30h
 - Eskil: ~30h
 - Gustav: ~25h
 - Patrik: ~30h

#### Lessons  
##### What lessons have you learned?
- Collaborating in a group while using GitLab and its functionalities.
- For coding projects, it is important to set up a mutual file environment that interfaces with all users. 
- Knowledge about how to work with pushing contributions.
- Interacting with the gitlab platform and its tools and processes.
- This isn’t the first distance project, so it isn’t exactly new knowledge. But again, the notion is reaffirmed that short distance projects with foreign people with different backgrounds, experience, life situations and ambitions is a tricky puzzle to manage. I would say we managed it OK! 
  
##### What should you have done differently if you now were facing a similar project?  
 Considering that it is an examinable project where everyone shall be involved in all parts of the project, there isn't much significant that would have been done differently. A result of higher quality, or a result of at a lower effort cost (as is common in most workplace projects) surely could be accomplished by optimizing the usage of competence. However, that approach does not align with the purpose of this project which also entails a high degree of personal development and equal examination. 
 
 Something that could be tested is discussing and working out different solution concepts as a group for the respective assignments, before diving into the assignment. In this case, because we lacked adequate understand about the assignments and concepts in question, we resorted to divide responsibility in researching assignments and related solution concepts before initiating any team discussion around different solution concepts.
 
 Something else that could be beneficial under certain circumstances is drawing/sketching up the concept more clearly before starting to code to lessen efforts into brute trial and error.

