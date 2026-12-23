'''
Program 21: Find the second-largest number
Program 21
 Beginner–Intermediate

Problem: Find the second-largest distinct number in a list without using sort() or max().
Example:
numbers = [10, 25, 5, 40, 15]
25

'''
numbers = [10, 25, 5, 40, 15]

largest=numbers[0]
second_largest=numbers[0]

for i in numbers:  

    if i>largest:
        second_largest=largest
        largest=i

    elif i>second_largest and i<largest:
        second_largest=i
        
print(second_largest)



