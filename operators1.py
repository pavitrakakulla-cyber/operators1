Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#airthmetic operators
a=7
b=9
print(a+b)
16
print(a-b)
-2
print(a*b)
63
print(a//b)
0
print(a/b)
0.7777777777777778
print(a**b)
40353607
print(a%b)
7
a
7
#assignment opertors
a=9
b=4
a+=b
a
13
a-=b
a
9
a*=b
a
36
a//=b
a
9
a/=b
a
2.25
a**=b
a
25.62890625
a%=b
a
1.62890625
b
4
b+=a
b
5.62890625
a=7
b=9
b
9
b+=a
b
16
b-=a
b
9
b*=a
b
63
b//=a
b
9
b/=a
b
1.2857142857142858
b**=a
b
5.8077950999522825
b%=a
b
5.8077950999522825
#comparision operator
a=3
b=4
a<b
True
b>a
True
a<=b
True
b>=a
True
a!=b
True
a==b
False
#logical operators
a=6
b=6
a<b and b>a
False
a=6
b=8
a<b and b>a
True
a<=b and b>=a
True
a!=b and b==a
False
a<b or b>a
True
a<=b or b>=a
True
a!=b or b==a
True
not True
False
not False
True
#identify operators
a=8
if type(a) is int
SyntaxError: expected ':'
if type(a) is int:
    print("it is int")

    
it is int
if type(a) is float:
    print("a is int")

    

if type(a) in not float:
    
SyntaxError: invalid syntax
if type(a) is not float:
    print(" a is int")

    
 a is int
#membersip
 
a=5,6,7,8,2,9
>>> if 6 in a:
...     print(6)
... 
...     
6
>>> if 3 in a:
...     print(3)
... 
...     
>>> if 10 not in a:
...     print(10)
... 
...     
10
>>> #bitwise operator
>>> a=7
>>> b=8
>>> a&b
0
>>> bin(7)
'0b111'
>>> bin(8)
'0b1000'
>>> a|b
15
>>> a^b
15
>>> ~a
-8
>>> ~b
-9
