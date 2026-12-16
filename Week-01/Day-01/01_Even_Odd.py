#Write a Python program that accepts a number from the user and checks whether the number is Even or Odd.

'''

Remember this rule: % modulo operator returns the remainder of a division operation.
- If a number divided by 2 has remainder 0 → Even.
- If a number divided by 2 has remainder 1 → Odd.

/ gives us the division result.

% gives us the remainder.

That's why % is useful for checking even and odd numbers.

Enter a number: 7
Output: 7 is an Odd number
'''

num= int(input('enter a number'))
if num%2==0:
    print('even')
else:
    print('odd')

