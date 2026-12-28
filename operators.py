Python 3.12.2 (tags/v3.12.2:6abddd9, Feb  6 2024, 21:26:36) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a=10
b=20
print(a+b)
30
a=10
b=40
c=a+b
print(c)
50
a=40
b=10
print(a-b)
30
a=5
b=3
print(a*b)
15
a=10
b=3
print(a/b)
3.3333333333333335
a=5
b=2
print(a/b)
2.5
a=5
b=2
print(a//b)
2
a=10
b=3
print(a//b)
3
a=10
b=3
print(a%b)
1
a=3
b=2
print(a**b)
9
a=5
a+=5
print(a)
10
a=10
a-=2
print(a)
8
a=10
a*=2
print(a)
20
a=10
a/=2
print(a)
5.0
a=10
a**=2
print(a)
100
a=20
a//=4
print(a)
5
a=20
b%=3
print(a)
20
a=10
b%=3
print(a)
10
a=10
a%=3
print(a)
1
age=18
print(age==18)
True
print(age!=18)
False
age=20
print(age>18)
True
print(age<18)
False
age=18
print(age>=18)
True
age=20
print(age>=18)
True
age=17
print(age<=18)
True
age=20
print(age<=20)
True
age=18
has_secured=True
print(age and has_secured)
True
print(age or has_secured)
18
print(age>=20 or has_secured)
True
print(age>=20 and has_secured)
False
print(not has_secured)
False
age=18
has_secured=14
print(age>=20 and has_secured>=12)
False
>>> print(has_secured)
14
>>> print(age or has_secured)
18
>>> PFS_batch=["surya","Akshya",Harini"]
...            
SyntaxError: unterminated string literal (detected at line 1)
>>> PFS_batch=["surya","Akshya","Harini"]
...            
>>> print("surya" in PFS_batch)
...            
True
>>> print("pravallika" not in PFS_batch)
...            
True
>>> print("surya" not in PFS_batch)
...            
False
>>> a=[1,2]
...            
>>> b=[1,2]
...            
>>> c=a
...            
>>> print(a==b)
...            
True
>>> print(a is b)
...            
False
>>> print(id(a))
...            
2095842653376
>>> print(id(b))
...            
2095842654272
>>> print(a is c)
...            
True
>>> print(a is not b)
...            
True
>>> print(a is not c)
...            
False
