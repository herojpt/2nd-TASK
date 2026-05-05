username = input("Enter your username: ")
password = input("Enter your password: ")
if username == "admin":
    if password == "pass123":
        print("Login successful!")
    else:
        print("Incorrect password.")
else:
    print("Username not found.")