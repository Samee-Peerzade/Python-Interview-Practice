'''Write a Python program that:
1. Takes a word from the user.
2. Reverses the word.
3. Compares the original word with the reversed word.
4. Prints whether it is a palindrome.

example:
- LEVEL → Palindrome
- MOM → Palindrome
- RACE → Not a palindrome

A palindrome is a word that reads the same forward and backward.
'''

word = input('enter the word')

reversedd='' 

for i in word:
    reversedd= i+reversedd

if word==reversedd:
    print('palindrome')
else:
    print('not palidrom')

print(reversedd)
