Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #ARITHEMATIC OPERATORS
>>> a=5
>>> b=4
>>> print(a+b) #addition
9
>>> print(a-b) #subtraction
1
>>> print(a*b) #multiplication
20
>>> print(a//b) #integer division
1
>>> print(a/b) #float division
1.25
>>> print(a%b) #modulus
1
>>> print(a**b) #exponential (power)
625
>>> 
>>> # ASSIGNMENT OPERATORS
>>> a=3
>>> b=5
>>> print(a+=b)
SyntaxError: invalid syntax
>>> a+=b
>>> a
8
>>> b
5
>>> a-=b
>>> a
3
>>> a*=b
>>> a
15
>>> a//=b
>>> a
3
>>> a/=b
>>> a
0.6
>>> a%=b
>>> a
0.6
>>> a**=b
>>> a
0.07775999999999998
b
5
b+=a
b
5.07776

# COMPARISION OPERATORS
a=4
b=8
a<b
True
a>b
False
a<=b
True
a>=b
False
a!=b
True
a==b
False
b=4
a==b
True

# LOGICAL OPERATORS
a=3
b=9
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False
a<b or b<a
True
a<=b or b>=a
True
a!=b or b==a
True
not True
False
not False
True

# IDENTIFY OPERATORS
a=8
if type(a) is int:
    print("TRUE ==> IT IS INT")

    
TRUE ==> IT IS INT
# DOUBLE ENTER THEN OUTPUT PRINTS
if type(a) is not int:
    print("FALSE")

    

# MEMBERSHIP OPERATORS (CHECKING)
a=0,1,2,3,4,5,6,7,8,9,10
if 8 in a:
    print("TRUE")
    print(8)

    
TRUE
8
if 20 not in a:
    print("NOT THERE")

    
NOT THERE
a="python",30,"java",2.78,"Hani"
if "Hani" in a:
    print("TRUE")
    print("Hani")

    
TRUE
Hani
