students = {
    "Asha": {"age": 20, "marks": 85, "skills":["python","sql"]},
    "Ravi": {"age":21, "marks": 55, "skills": ["python"]},
}
name = input("Enter student name: ")
skill = input("Enter skill: ").lower()
if name not in students:
    print("student does not exist")
elif skill not in students[name]["skills"]:
    print("Required skill missing")
elif stidents[name]["marks"] <= 60:
    print("Marks must be above 60")
else:
    print("Eligible for Internship")
                    
