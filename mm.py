chocolate_type=int(input("Enter the number of chocolates"))
if chocolate_type <= 10:
    total = chocolate_type * 3
else:
    total = (10*3)+((chocolate_type-10)*5)
print(total)    
