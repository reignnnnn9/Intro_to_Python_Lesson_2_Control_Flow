#Nested Conditions for complex logic - If statements inside if statement
# has_ticket = True
# has_id = True
# age = 17

# if has_ticket:
#     print("Ticket verified")
#     if has_id:
#         print("ID checked")
#         if age >= 18:
#             print("Welcome to the concert!")
#         else:
#             print("Sorry, this is a 18+ show")
#     else:
#         print("Please show ID at door")
# else:
#     print("You need a ticket to enter")


#Same logic, no nesting.
# if has_ticket and has_id and age >= 18:
#     print("Ticket verified")
#     print("ID checked")
#     print("Welcome to the concert")
# elif has_ticket and has_id and age < 18:
#     print("Ticket verified")
#     print("ID checked")
#     print("Sorry, this is a 18+ show")
# elif has_ticket and not has_id:
#     print("Ticket verified")
#     print("Please show ID at door")
# else:
#     print("You need a ticket to enter") 


#Error checking
# age = in(input("Enter your age: "))
# print(f"You are {age} years old")

# print("program continues")

# try: 
#     age = int(input("Enter your age: "))
#     print(f"You are {age} years old")
# except ValueError:
#     print("Please enter a valid number")

# print("program continues")

try:
    num1 = int(input("Enter your first number: "))
    num2 = int(input("Enter your second number: "))
    result = num1/num2
    print(f"{num1} / {num2} = {result}")
except ValueError as v:
    print("Please enter a valid number")
    print(v)
except ZeroDivisionError:
    print("Cannot divide by zero")
except Exception as e: #e=Exception
    print(f"Something unexpected happened: {e}") #used to print error message 

print("program continues")