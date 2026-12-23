'''Program 23 – Move all zeros to the end of a list.

numbers = [0, 1, 0, 3, 12]
output=[1, 3, 12, 0, 0]


hint:Your task
Use a for loop to check every number.
- If the number is 0, add it to zeros.
- Otherwise, add it to result.
Hint: Use .append() to add an item to a list.

'''

numbers = [0, 1, 0, 3, 12]

result=[]
zeros=[]

for i in numbers:
    if i==0:
        zeros.append(i)
    else:
        result.append(i)


print(result+zeros)
