'''
Program 22
Find the second-smallest distinct number without using sort() or min().

numbers = [10, 25, 5, 40, 15]

OUTPUT : 5


Understand the logic
Suppose:
- smallest = 10
- second_smallest = 15
- Current number i = 5
Since 5 is smaller than 10:
1. Move the old smallest (10) into second_smallest.
2. Update smallest to 5.

'''

numbers = [200,100,300]

smallest = numbers[0]
second_smallest = numbers[0]

for i in numbers:
    if i < smallest:
        second_smallest = smallest
        smallest = i

    elif i < second_smallest and i > smallest:
        second_smallest = i

print(second_smallest)


