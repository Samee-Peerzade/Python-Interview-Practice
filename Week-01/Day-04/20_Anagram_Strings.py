'''Program 20: Check whether two strings are anagrams
Program 20
 Final program of Day 04
What is an anagram?

Two words are anagrams if they contain exactly the same letters, but in a different order.

Examples:
- listen and silent → Anagrams
- heart and earth → Anagrams
- hello and world → Not anagrams
Your task: Ask the user to enter two words and check whether they are anagrams.

Hint: Python has a built-in function called sorted().

'''

word1 = input('enter a word')
word2 = input('enter a word')

if sorted(word1)==sorted(word2):
    print('anagram')
else:
    print('not anagram')
