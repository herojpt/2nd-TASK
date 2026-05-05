age = int(input("Enter your age: "))
gender = input("Enter your gender: ")
days = int(input("Enter number of working days: "))
if 18<= age <30 and gender == "M":
    wage = 700 * days
    print("Net Salary: Rs.", wage)
elif 18<= age <30 and gender == "F":
    wage = 750 * days
    print("Net Salary: Rs.", wage)
elif 30<= age <=40 and gender == "M":
    wage = 800 * days
    print("Net Salary: Rs.", wage)
elif 30<= age <=40 and gender == "F":
    wage = 850 * days
    print("Net Salary: Rs.", wage)
else:
    print("Invalid input")

