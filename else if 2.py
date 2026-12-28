cgpa = float(input("enter the cgpa"))
back_logs=int(input("Enter the number"))
if cgpa >=7.5:
    if back_logs==0:
        print("eligibility")
    else:
        print("clear the backlogs")
else:
    print("cgpa is below 7.5")
             
