'''
Program 25 – Find the frequency of each element in a list.
numbers = [1, 2, 2, 3, 1, 2]

We need to count how many times each number appears.

Expected output:
1 appears 2 times
2 appears 3 times
3 appears 1 time

'''

numbers = [1, 2, 2, 3, 1, 2]

frequency = {}

for i in numbers:
    if i in frequency:
        frequency[i] = frequency[i] + 1
    else:
        frequency[i] = 1

print(frequency)

'''
Remember
- frequency[i] means the count belonging to number i.
- frequency[i] + 1 increases that count.
- frequency[i] = 1 creates a new entry.

'''