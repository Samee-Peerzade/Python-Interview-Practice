'''Problem: Write a Python program to calculate the sum of all digits in a number.

Input: 1234
Output: 10

Operation	Result
1234 % 10	4
1234 // 10	123
123 % 10	3
123 // 10	12

567 % 10 = 7 (remainder)
567 // 10 = 56 (quotient)

Remember this comparison
Python keyword	When to use:

if -	Make a decision	Is number positive?
for -	Visit each item	Print every letter
while - Repeat until condition is false	Count until zero


Remember these three things
Code	What it does
number % 10	--- Takes the last digit
total + digit	---Adds the digit
number // 10	--- Removes the last digit
And while means: Keep repeating as long as the condition is true.
'''


number=int(input('enter a number'))

total = 0 

while number>0:
    digit=number%10 # % it consider the last bit
    total = total + digit
    number = number // 10  # removes the last bit S

print(total)  

# 123 = % = 3 sends to total 0+3=3 , // - inside loop 12 > 0 , 12%10= 2 , 3+2=5, 1 same 
