Python 3.12.2 (tags/v3.12.2:6abddd9, Feb  6 2024, 21:26:36) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
first_name ="Muddana"
last_name = "Pravallika"
print(first_name + " "+last_name)
Muddana Pravallika
print("akash" * 3)
akashakashakash
print("akash "* 3)
akash akash akash 
text="python"
print(sorted(text))
['h', 'n', 'o', 'p', 't', 'y']
print(sorted(text,reverse=True))
['y', 't', 'p', 'o', 'n', 'h']
print(ord('A'))
65
print(chr(65))
A
print(ord('a'))
97
print(chr(97))
a
print("Raju".upper())
RAJU
print("SITA".lower())
sita
print("sita".lower())
sita
print("raga pravallika".title())
Raga Pravallika
print("deekshitha".capitalize())
Deekshitha
print("Prabhas".swapcase())
pRABHAS
print("sudha".casefold())
sudha
print("Python".center(5,"*"))
Python
print("Python".center(10, "*"))
**Python**
print("pyt".ljust(5, "-"))
pyt--
print("pyt".ljust(3,"-"))
pyt
print("pyt".rjust(5,"-"))
--pyt
print("pyt".rjust(10,"-"))
-------pyt
print("42".zfil(5))
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    print("42".zfil(5))
AttributeError: 'str' object has no attribute 'zfil'. Did you mean: 'zfill'?
print("42".zfill(5))
00042
print("42".zfill(0))
42
print("hello".find('1'))
-1
text="hello"
print(text[0:2])
he
print(text[2:])
llo
print(text[:2])
he
print("hello".rfind('l'))
3
print("hello".index('e'))
1
print("hello".rindex('e'))
1
print("hello".find('p'))
-1
print("hello".rindex('l'))
3
print("hello".rfind("z"))
-1
print("python".startswith("p"))
True
print("python".startswith("p"))
True
print("Hello".endswith("on"))
False
print("Hello".endswith("lo"))
True
print('hello'.endswith('o'))
True
print("hello".isalpha())
True
print("123".isalpha())
False
print("hello".isalnum())
True
print("abc123".isalnum())
True
print("*&".isalnum())
False
print("pravallika".isupper())
False
>>> print("pravallika".islower())
True
>>> print("Hello World".istitle())
True
>>> print("Variable1".isidentifier())
True
>>> print("123".isdigit())
True
>>> print("123".isalnum())
True
>>> print("hello".isdigit())
False
>>> print("hai".replace("a","i"))
hii
>>> print("hello".replace("l","p"))
heppo
>>> text="python@123#"
>>> a=str.maketrans(" "," ","@#")
>>> r=text.translate(a)
>>> print(r)
python123
>>> text = "hello@123#"
>>> a=str.maketrans("helo","1234","@#")
>>> r=text.translate(a)
>>> print(r)
12334123
>>> print("hello ".strip())
hello
>>> print("----hello".strip())
----hello
>>> print("-----hello".lstrip("-"))
hello
>>> print("hello------".rstrip("-"))
hello
>>> print("hello*******".rstrip("-"))
hello*******
>>> print("hello",encode('utf-8'))
Traceback (most recent call last):
  File "<pyshell#75>", line 1, in <module>
    print("hello",encode('utf-8'))
NameError: name 'encode' is not defined
>>> print(b'hello'.decode('utf-8'))
hello
>>> print("hello".encode('utf-8'))
b'hello'
