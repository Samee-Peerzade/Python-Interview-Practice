'''Program 17: Reverse a list

Problem: Reverse the order of numbers in a list without using Python's built-in reverse() method or slicing.

numbers = [10, 20, 30, 40, 50]

[50, 40, 30, 20, 10]

'''

numbers = [10, 20, 30, 40, 50]
reversed=[]

for i in numbers:
    reversed.insert(0,i)
    
print(reversed)
