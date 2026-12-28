Python 3.12.2 (tags/v3.12.2:6abddd9, Feb  6 2024, 21:26:36) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
text = "Python Java c c++")
SyntaxError: unmatched ')'
>>> text = "Python Java c c++"
>>> result = text.split()
>>> print(result)
['Python', 'Java', 'c', 'c++']
>>> text = "Hello\nPython\nWorld"
>>> result = text.splitlines()
>>> print(result)
['Hello', 'Python', 'World']
>>> text = "Python is eaasy"
>>> result = text.partition()
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    result = text.partition()
TypeError: str.partition() takes exactly one argument (0 given)
>>> text = "Python is eaasy"
... result = text.partition("is")
SyntaxError: multiple statements found while compiling a single statement
>>> text = "Pythom is easy"
>>> result = text.partition("is")
>>> print(result)
('Pythom ', 'is', ' easy')
>>> text = "apple,banana,mango"
>>> result = text.rsplit(",", 1)
>>> print(result)
['apple,banana', 'mango']
>>> text = Python is easy and powerful")
SyntaxError: unterminated string literal (detected at line 1)
>>> text = "Python is easy and powerful"
>>> result = text.partition("easy")
>>> print(result)
('Python is ', 'easy', ' and powerful')
>>> text = "python is easy"
>>> result = text.rpartition("is")
>>> print(result)
('python ', 'is', ' easy')
>>> text = "java","python","c"
>>> result = text.join("-")
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    result = text.join("-")
AttributeError: 'tuple' object has no attribute 'join'
>>> text =("java", "python", "c")
>>> result = "-".join(text)
>>> print(result)
java-python-c
