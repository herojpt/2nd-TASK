age = int(input("Enter your age: "))
membership = input("Do you have a membership? (yes/no): ")
if age < 12:
    print("Ticket is free")
else:
    if age > 60:
        print("Ticket is rs 100")
    else:
        if membership == "yes" :
            print("Ticket is rs 150")
        else:
            print("Ticket is rs 200")