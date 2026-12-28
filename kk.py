ch=input("enter a name :")
if ch.lower() in "aeiou":
    print("vowel")
elif ch.isalpha() :
     print("consonant")
elif ch.isdigit():
     print("digit")
else:
     print("symbol")
