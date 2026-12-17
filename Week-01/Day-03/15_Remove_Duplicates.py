'''
Program 15: Remove duplicates from a list

 Final program of Day 03


Problem: Remove duplicate numbers from a list without using set().

Example:
numbers = [1, 2, 3, 2, 4, 1, 5]


Expected output:
[1, 2, 3, 4, 5]

'''


numbers = [1, 2, 3, 2, 4, 1, 5]
seen=[]

for i in numbers:
    if i not in seen:
        seen.append(i)
print(seen)





'''
# Rember this program learned at day 2
numbers = [1, 2, 3, 2, 4, 1, 5]

duplicates=[]
seen=[]

for i in numbers:
    if i in seen:
        duplicates.append(i)
    else:
        seen.append(i)

print(seen)
'''