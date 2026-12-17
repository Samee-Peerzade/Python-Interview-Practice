'''Program 07: Count the Number of Digits
Problem: Write a Python program to count how many digits are present in a number.

Examples:
Input	Output
12345	5
789	    3
46	    2
5	    1


For input 12345:
Loop	Digit extracted	Count	Number after // 10
1	     5	          1	                      1234
2	     4	          2	                      123
3	     3	          3	                      12
4	     2	          4	                      1
5	     1	          5	                      0

'''
num=int(input('enter the number '))

count=0

while num>0:
    digit=num%10
    count=count+1
    num=num//10

print(count)