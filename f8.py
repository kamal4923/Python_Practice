Python 3.12.2 (tags/v3.12.2:6abddd9, Feb  6 2024, 21:26:36) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a=[10,20,30]
b=[30,40,50]
print
<built-in function print>
print(a+b)
[10, 20, 30, 30, 40, 50]
print(a*3)
[10, 20, 30, 10, 20, 30, 10, 20, 30]
print(10 in a)
True
print(100 not in b)
True
a=["pravallika","rama krishna","preeti"]
b=a.append("surya")
print(b)
None
a=[10,20,30,40]
a.append(50)
print(a)
[10, 20, 30, 40, 50]
a.extend([60,70,80])
print(a)
[10, 20, 30, 40, 50, 60, 70, 80]
print(a.extend([10,20]))
None
a.remove(30)
print(a)
[10, 20, 40, 50, 60, 70, 80, 10, 20]
a.remove([0:3])
SyntaxError: invalid syntax
print(a[0:2])
[10, 20]
a=[100,102,103,104]
a.insert(1,101)
print(a)
[100, 101, 102, 103, 104]
print(a.pop())
104
print(a)
[100, 101, 102, 103]
print(a.pop(1))
101
print(a)
[100, 102, 103]
a=[102,105,106,106]
a.count(102)
1
a.count(106)
2
a.clear()
print(a)
[]
a=[40,20,10,90]
a.sort()
print(a)
[10, 20, 40, 90]
a.reverse()
print(a)
[90, 40, 20, 10]
del a
print(a)
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined
print(a.copy())
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    print(a.copy())
NameError: name 'a' is not defined
a=[10,20,30]
a.copy()
[10, 20, 30]
a=[40,90,30]
b=sorted(a)
print(b)
[30, 40, 90]
print(sorted(a))
[30, 40, 90]
a=(10,20,30)
a.index(20)
1
print(a.count(10))
1
a=[[1,2],[3,4]]
print(a[0])
[1, 2]
print
<built-in function print>
print(a[0][0])
1
print(a[1][1])
4
print(a[0][1])
2
print(a[1][0])
3
a=((10,20),(90,100))
print(a[0][0])
10
print(a[1][0])
90
s={10,20.30}
print(30 is s)
False
print(30 is in s)
SyntaxError: invalid syntax
s={10,20,30}
print(30 in s)
True
s1={10,20,30,40}
s2={40,50,100,200,300}
print(s1.union(s2))
{100, 40, 200, 10, 300, 50, 20, 30}
print(s1.intersection(s2))
{40}
print(s1.difference(s2))
{10, 20, 30}
print(s2.difference(s1))
{200, 50, 100, 300}
print(s1.symmetrice_difference(s2))
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    print(s1.symmetrice_difference(s2))
AttributeError: 'set' object has no attribute 'symmetrice_difference'. Did you mean: 'symmetric_difference'?
print(s1.symmetrice_difference(s1))
Traceback (most recent call last):
  File "<pyshell#71>", line 1, in <module>
    print(s1.symmetrice_difference(s1))
AttributeError: 'set' object has no attribute 'symmetrice_difference'. Did you mean: 'symmetric_difference'?
print(s1.symmetrice_difference(s2))
Traceback (most recent call last):
  File "<pyshell#72>", line 1, in <module>
    print(s1.symmetrice_difference(s2))
AttributeError: 'set' object has no attribute 'symmetrice_difference'. Did you mean: 'symmetric_difference'?
print(s1.symmetric_difference(s2))
{50, 100, 20, 10, 300, 30, 200}
print(s2.difference(s1))
{200, 50, 100, 300}
a={10,20,30,40,50}
b={20,30,40}
print(a.issubset(b))
False
print(b.issubset(a))
True
print(a.issuperset(b))
True
print(b.issuperset(a))
False
>>> s={12,13,14,15}
>>> s.add{16}
SyntaxError: invalid syntax
>>> s.add(16)
>>> print(s)
{12, 13, 14, 15, 16}
>>> s.update([17,18])
>>> print(s)
{12, 13, 14, 15, 16, 17, 18}
>>> s.pop()
12
>>> s.pop()
13
>>> s.pop()
14
>>> s.count(12)
Traceback (most recent call last):
  File "<pyshell#90>", line 1, in <module>
    s.count(12)
AttributeError: 'set' object has no attribute 'count'
>>> s.remove(18)
>>> print(s)
{15, 16, 17}
>>> s=[10,20,30]
>>> print(s[0:2])
[10, 20]
>>> s={10,20,30}
>>> print(s[0:4])
Traceback (most recent call last):
  File "<pyshell#96>", line 1, in <module>
    print(s[0:4])
TypeError: 'set' object is not subscriptable
>>> s.clear()
>>> print(s)
set()
>>> s.discard(30)
>>> print(s)
set()
>>> s1={10,20,30,40}
>>> s1.discard(40)
>>> print(s1)
{10, 20, 30}
>>> s1.discard(100)
>>> print(s1)
{10, 20, 30}
