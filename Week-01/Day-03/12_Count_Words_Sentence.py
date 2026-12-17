'''Program 12: Count words in a sentence

Problem: Ask the user to enter a sentence and count how many words it contains.

Example:
Enter a sentence: Python is easy to learn
Number of words: 5


Hint: Use .split() to separate a sentence into individual words.

'''

sentence=input('enter a sentence')
count=sentence.split()
print(len(count))