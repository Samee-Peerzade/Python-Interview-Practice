'''Program 14: Find the smallest number in a list

Problem: Find the smallest number without using Python's built-in min() function.

Example:
numbers = [10, 25, 5, 40, 15]


Expected output:
5

'''

numbers = [10, 25, 5, 40, 15]

smallest=numbers[0]

for i in numbers:
    if i<smallest:
        smallest=i

print(smallest)