'''
Problem: Ask the user to enter a word and a character. Count how many times that character appears.

Enter a word: programming = word
Enter a character: m      = character 
Character appears: 2 times = i

# remember program 9 how we counted the vowels
'''

word=input('enter a word')
character=input('enter a character')

count=0


for i in word:
    if i == character:
        count=count+1
       

print(count)