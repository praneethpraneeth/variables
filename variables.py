Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> print(10+20)
30
>>> #variables
>>> a=10
>>> print(a)
10
>>> c=20
>>> print(c
...     )
20
>>> d=50
>>> print(D)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    print(D)
NameError: name 'D' is not defined. Did you mean: 'd'?
>>> print(d)
50
5=10
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
a5=10
print(a5)
10
10a=30
SyntaxError: invalid decimal literal
#don't start with keyword
a0123456789=100
print(a0123456789)
100
if=200
SyntaxError: invalid syntax
while(20)
SyntaxError: expected ':'
for(200--00)
SyntaxError: cannot assign to expression
for=3
SyntaxError: invalid syntax
#Group of Characters in single variable
city="vja"
print(city)
vja
name="abhishek"
print(name)
abhishek
country="india"
country
'india'
print(country)
india
mobileno=9390758579
print(mobileno)
9390758579
fname="abhi"
lname="shek"
print(fname+lname)
abhishek
print(fname + " "+lname)
abhi shek
print(fname,lname)
abhi shek
#variables are seperated with ;
a=10,b=30
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
a=10;b=3
print(a,b)
10 3
print(a+b)
13
a=b=c=50
print(a,b,c)
50 50 50
a,b,c=10,20,30
print(a,b,c)
10 20 30
a,b,c=50
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    a,b,c=50
TypeError: cannot unpack non-iterable int object
print(a,b,c)
10 20 30
#unpacking variables
a,b,c=(20,30,40)
print(a,b,c)
20 30 40
z=10
print(z)
10
del(z)
print(z)
Traceback (most recent call last):
  File "<pyshell#53>", line 1, in <module>
    print(z)
NameError: name 'z' is not defined
#Special Characters
@=100
SyntaxError: invalid syntax
$=100
SyntaxError: invalid syntax
_=40
print(_)
40
 =50
 
SyntaxError: unexpected indent
#NO Spaces
first name="Abhishek"
SyntaxError: invalid syntax
first_name="abhishek"
print(first_name)
abhishek
firstName="abhishek"
print(firstName)
abhishek
#Case Sensitive
age=10
print(age)
10
Age=20
print(Age)
20
AGE=30
print(AGE)
30
first@name="Abhishek"
SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?
mail="abhishekjajimoggala@gmail.com"
print(mail)
abhishekjajimoggala@gmail.com
