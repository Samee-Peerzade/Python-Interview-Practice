'''
Factorial number 
5! = 5 \times 4 \times 3 \times 2 \times 1 = 120

formula =n(n-1)//2
'''

n = int(input('enter a number for factorial'))

factorial=1  # multiplication identity is 1

while n>0:
    factorial = factorial * n 
    n=n-1

print(factorial)