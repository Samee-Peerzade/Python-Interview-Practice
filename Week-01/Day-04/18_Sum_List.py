'''Program 18: Sum all numbers in a list
Program 18
Problem: Calculate the sum of all numbers without using sum().

numbers = [10, 20, 30, 40, 50]
output=150
'''
numbers = [10, 20, 30, 40, 50]
total=0

for i in numbers:
    #total=sum(numbers)
    total=i+total
print(total)
