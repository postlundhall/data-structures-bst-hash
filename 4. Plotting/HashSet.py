# Hashing table

from dataclasses import dataclass


@dataclass
class HashSet:
    # Creates the initial bucket
    def init(self):
        self.buckets = []
        self.size = 0
        for _ in range(8):
            self.buckets.append([])

    # gets the hash value for the word
    def get_hash(self):
        h = 0
        b = 1
        for c in self.buckets:
            h += b*chr(c)
            b += 1
        return h

    # Creates a copy of the bucket list and then clears the bucket list.
    # It then doubles the size of the bucket and adds all the words
    # that were copied. It then adds the words to the new enlarged
    # bucket.
    def rehash(self):
        copy = self.buckets.copy()
        self.buckets.clear()
        self.size = 0

        for _ in range(2*len(copy)):
            self.buckets.append([])

        for b in copy:
            for n in b:
                self.add(n)

    # This part adds word to bucket if its not already added
    # If the word is not added it will be but the append(word) and after
    # it also checks if the size of the bucket is equal to 8 (size
    # of the buckets.)
    # If the bucket cointains 8, the bucket is full and
    # the rehash function creates a new bucket.
    def add(self, word):
        h = hash(word)
        b = h % len(self.buckets)
        bucket = self.buckets[b]
        if word not in bucket:
            bucket.append(word)
            self.size += 1

            if self.size == len(self.buckets):
                self.rehash()

    # For every word added from the funtion "set"
    # creates a string with space between every word
    def to_string(self):
        string = ''
        for i in self.set():
            # This specific part creates a space between every word,
            # otherwise it becomes one long string.
            string += f'{i} '
        return string

    # This part counts the unique words in selected text
    def get_size(self):
        return self.size

    # This part checks wether the word exist in bucket and if it does
    # it returns True othereise False
    def contains(self, word):
        h = hash(word)
        b = h % len(self.buckets)
        if word in self.buckets[b]:
            return True
        return False

    # Simply reurns the lenght of the bucket list
    def bucket_list_size(self):
        return len(self.buckets)

    # This part simply remove words from the bucket
    # and has the same function as add and contains.
    # Finding the word and looking if it exist in a bucket,
    # and if the suggested word exist in bucket it is removed from
    # bucket. It then returns the new bucket without the word.
    def remove(self, word):
        h = hash(word)
        b = h % len(self.buckets)
        bucket = self.buckets[b]
        for string in bucket:
            if string == word:
                bucket.remove(string)
                self.size -= 1
                break

    # Check the max size of a bucket
    def max_bucket_size(self):
        max_bucket = 0
        for string in self.buckets:
            if type(string) == list and len(string) > max_bucket:
                max_bucket = len(string)
        return max_bucket

    # This is a function that returns a list from the words that only
    # exist in the bucket list.
    # If the word exist in the bucket list add the word to the list
    def set(self):
        set_list = []
        for _ in self.buckets:
            for words in _:
                set_list += [words]
        return set_list
