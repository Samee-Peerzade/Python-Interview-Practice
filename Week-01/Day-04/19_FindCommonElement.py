'''Program 19: Find common elements in two lists
Program 19
Problem: Find numbers that appear in both lists.

list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

[3, 4, 5]

Hint
We'll use:
- for to visit numbers in the first list.
- if to check whether each number exists in the second list.
- append() to store common numbers.

'''
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

common=[]

for i in list1:
    if i in list2:
        
        common.append(i)

print(common)



