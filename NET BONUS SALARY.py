year_service = int(input("Enter the number of years of service: "))
salary = int(input("Enter the salary: "))
if year_service > 5:
    bonus = 0.05 * salary
    print("Net Bonus amount: Rs.", bonus)
    print("Total Salary: Rs.", salary + bonus)
else:
    print("Not eligible for bonus")
    
