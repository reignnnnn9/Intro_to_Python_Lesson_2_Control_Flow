correct_username = "reignnnnn"
correct_password = "999legacy"

username = input("Enter your username: ")
password = input("Enter your password: ")

if username == correct_username and password == correct_password:
    print("Welcome!")
elif username != correct_username and password != correct_password:
    print("Invalid credentials")
elif username != correct_username:
    print("Username not found")
elif password != correct_password:
    print("Incorrect password")