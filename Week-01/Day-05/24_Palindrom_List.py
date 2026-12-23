'''Program 24 – Check whether a list is a palindrome.

A palindrome list reads the same forward and backward.

Example:

numbers = [1, 2, 3, 2, 1]
Palindrome

Another example:

numbers = [1, 2, 3, 4]
Not a palindrome

Step 1: Create an empty list
numbers = [1, 2, 3, 2, 1]

reversed_list = []


Step 2: Your task
Use a for loop to reverse the list.

Hint: Remember how we reversed a list in Program 17 using:

'''

numbers = [1, 2, 3, 2, 1]

reversed_list = []

for i in numbers:
    reversed_list.insert(0, i)
    
if numbers == reversed_list:
    print("Palindrome")
else:
    print("Not a palindrome")

print(reversed_list)