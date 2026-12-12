Python 3.12.2 (tags/v3.12.2:6abddd9, Feb  6 2024, 21:26:36) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a= 5
" " " this is addition of 2 numbers " " "
'  this is addition of 2 numbers  '
print(a)
5
a=10
b=20
print(a)
10
print(b)
20
a=10
b=20
a,b=b,a
print(a)
20
print(b)
10
a=10
b=20
temp=a
print(a)
10
print(temp)
10
print(b)
20
a='codegan'
print(a)
codegan
a=
SyntaxError: invalid syntax
a="codegan"
print(a)
codegan
print(type(a))
<class 'str'>
a=
SyntaxError: invalid syntax
a="kamal"
print(a[0])
k
print(a[3])
a
print(a[2])
m
a=true
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    a=true
NameError: name 'true' is not defined. Did you mean: 'True'?
a=True
print(type(a))
<class 'bool'>
b= False
print(type(b))
<class 'bool'>
a=10
print(type(a))
<class 'int'>
b=10.5
print(type(b))
<class 'float'>
c=3+5j
print(type(c))
<class 'complex'>
print(c.real)
3.0
print(c.imag)
5.0
a=[10,20,30]
print(a)
[10, 20, 30]
a=[10,20,30,40,40]
print(a)
[10, 20, 30, 40, 40]
print(a[0])
10
print(a[-2])
40
a=[10,20,30]
print(type(a))
<class 'list'>
a=[10,20,30]
print(type(a))
<class 'list'>
print(a[0])
10
print(20,)
20
d=20,
print(type(d))
<class 'tuple'>
c=20.0,
print(type(c))
<class 'tuple'>
c=20.0
print(type(c))
<class 'float'>
p{'name','kamal','age':20}
SyntaxError: invalid syntax
p=
SyntaxError: invalid syntax
p={'name','kamal','age':20}
SyntaxError: invalid syntax
>>> p={'name','kamal','age',20}
>>> print(type(p))
<class 'set'>
>>> p={'name','kamal','age',:20}
SyntaxError: invalid syntax
>>> p={'name','kamal','age':,'20'}
SyntaxError: invalid syntax
>>> p={'name','kamal','age':'20'}
SyntaxError: invalid syntax
>>> p={'name':'kamal','age':20}
>>> print(type(p))
<class 'dict'>
>>> print(p['name'])
kamal
>>> print(p['age'])
20
>>> p['name']='kamal'
>>> print(p)
{'name': 'kamal', 'age': 20}
>>> a=[10,20,30,20]
>>> print(a)
[10, 20, 30, 20]
>>> a=[10,20,30,40,40]
>>> print(a)
[10, 20, 30, 40, 40]
>>> a={10,20,30,20}
>>> print(a)
{10, 20, 30}
>>> a={10,20,30,40,40}
>>> print(a)
{40, 10, 20, 30}
>>> a=Nnne
Traceback (most recent call last):
  File "<pyshell#86>", line 1, in <module>
    a=Nnne
NameError: name 'Nnne' is not defined. Did you mean: 'None'?
>>> a=None
>>> print(type(a))
<class 'NoneType'>
>>> print(type(c))
<class 'float'>
>>> c={}
>>> print(type(c))
<class 'dict'>
>>> print(type(d))
<class 'tuple'>
