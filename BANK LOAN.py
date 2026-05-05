age=int(input("What is your age? "))
salary=int(input("What is your salary? "))
cred_score=int(input("What is your credit score? "))
if age >= 21 and age <= 60:
    if salary >= 30000:
        if cred_score >= 700:
            print("You are eligible for a loan")
        else:
            print("You are not eligible for a loan due to your credit score")
    else:
        print("You are not eligible for a loan due to your salary")
else:
    print("You are not eligible for a loan due to your age")

# if age>=21 and age<=60 and salary>=30000 and cred_score>=700:
#     print("You are eligible for a loan")
# elif age < 21 or age > 60:
#     print("You are not eligible for a loan due to your age")
# elif salary < 30000:
#     print("You are not eligible for a loan due to your salary")
# elif cred_score < 700:
#     print("You are not eligible for a loan due to your credit score")
# else:
#     print("You are not eligible for a loan due to not meeting all the conditions")
