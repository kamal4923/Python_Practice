Python 3.12.2 (tags/v3.12.2:6abddd9, Feb  6 2024, 21:26:36) [MSC v.1937 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> student = {"Name":"Surya","age":19}
>>> print(student["Name"])
Surya
>>> print(student["Surya"])
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    print(student["Surya"])
KeyError: 'Surya'
>>> student["age"]=29
>>> print(student)
{'Name': 'Surya', 'age': 29}
>>> student["Name"]=
SyntaxError: invalid syntax
>>> student["Name"]="pravallika"
>>> peint(student)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    peint(student)
NameError: name 'peint' is not defined. Did you mean: 'print'?
>>> print(student)
{'Name': 'pravallika', 'age': 29}
>>> student["Job")="AI"_Engineer"
SyntaxError: closing parenthesis ')' does not match opening parenthesis '['
>>> student["Job"]="AI"_Engineer"
SyntaxError: unterminated string literal (detected at line 1)
>>> student["Job"]="AI_Engineer"
>>> print(student)
{'Name': 'pravallika', 'age': 29, 'Job': 'AI_Engineer'}
>>> sel student["age"]
SyntaxError: invalid syntax
>>> del student["age"]
>>> print(student)
{'Name': 'pravallika', 'Job': 'AI_Engineer'}
>>> print("name" in student)
False
>>> print("Name" not in student)
False
>>> print(len(student))
2
>>> print(mim(student))
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    print(mim(student))
NameError: name 'mim' is not defined. Did you mean: 'min'?
print(min(student))
Job
print(max(student))
Name
print(sorted(student))
['Job', 'Name']
print(any(student))
True
print(all(student))
True
a=(}
SyntaxError: closing parenthesis '}' does not match opening parenthesis '('
a={}
print(any(a))
False
s={"name":"Hemasri","age":18}
print(s.get("name"))
Hemasri
print(s.keys())
dict_keys(['name', 'age'])
print(s.values())
dict_values(['Hemasri', 18])
print(s.items())
dict_items([('name', 'Hemasri'), ('age', 18)])
print(s.copy())
{'name': 'Hemasri', 'age': 18}
print(s.pop())
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    print(s.pop())
TypeError: pop expected at least 1 argument, got 0
print(s.pop("age"))
18
print(s.values())
dict_values(['Hemasri'])
print(s.clear())
None
s={"Name":"Radha","Age":20}
print(s.popitem())
('Age', 20)
print(s)
{'Name': 'Radha'}
print(update({"Name":30}))
Traceback (most recent call last):
  File "<pyshell#41>", line 1, in <module>
    print(update({"Name":30}))
NameError: name 'update' is not defined
print(s.update({"Name":"Rajini"}))
None
s.update({"Name":"Rajini"})
print(s)
{'Name': 'Rajini'}
s.setdefault("course","CSE")
'CSE'
students = {
    "S1" : {"name":"Krishna","age":60},\
    "S2" : {"name": "Radha","age":65}
    }
print(students["S1"]["age"])
60
print(student["S2"]["name"])
Traceback (most recent call last):
  File "<pyshell#51>", line 1, in <module>
    print(student["S2"]["name"])
KeyError: 'S2'
print(student["S2"]["name"])
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    print(student["S2"]["name"])
KeyError: 'S2'
print(students["S2"]["name"])
Radha
