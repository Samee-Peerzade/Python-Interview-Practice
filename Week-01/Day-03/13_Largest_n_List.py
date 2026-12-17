'''Program 13: Find the largest number in a list
Program 13
Problem: Find the largest number without using Python's built-in max() function.

Example:
numbers = [10, 25, 5, 40, 15]
Output: 40


Hint: We'll use:
- for to visit each number.
- if to compare numbers.
- A variable to remember the largest number found so far.

'''
numbers = [10, 25, 5, 40, 15]

largest=numbers[0]

for i in numbers:
    if i>largest:
        largest=i
print(largest)