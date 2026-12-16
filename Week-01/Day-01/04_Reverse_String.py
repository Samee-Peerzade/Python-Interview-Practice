'''Write a Python program that takes a word from the user and prints it in reverse.
hint : 
For example:
- First character c → c
- Next character a → ac
- Next character t → tac

Input:  python
Output: nohtyp

For input PYTHON, let's trace it:
Iteration	i	revers
1	P	P
2	Y	YP
3	T	TYP
4	H	HTYP
5	O	OHTYP
6	N	NOHTYP

without slice or reverse '''

word=input('enter a word to be reversed')
revers=''

for i in word:
    revers=i+revers

print(revers)