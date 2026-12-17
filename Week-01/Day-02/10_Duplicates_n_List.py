'''Program 10: Find Duplicates in a List
Problem: Write a Python program to find duplicate numbers in a list.

Example: 
numbers = [1, 2, 3, 2, 4, 5, 1]
duplicates : 2, 1
'''

numbers = [1, 2, 3, 2, 4, 5, 1]

duplicates = []
seen = []

for i in numbers:
    if i in seen:
        duplicates.append(i)
    else:
        seen.append(i)

print("Duplicates:", duplicates)
print('seen',seen)