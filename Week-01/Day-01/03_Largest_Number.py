'''
Write a Python program that accepts three numbers and prints the largest number.

Enter first number: 10
Enter second number: 25
Enter third number: 15

Largest number is 25
'''


num1=int(input('enter frst number'))
num2=int(input('enter second number'))
num3=int(input('enter the 3rd number'))

if num1>num2 and num1>num3:
    print('num1 is largest', num1)
elif num2>num1 and num2>num3:
    print('num2 is largest',num2)
else:
    print('num3 is larget', num3)