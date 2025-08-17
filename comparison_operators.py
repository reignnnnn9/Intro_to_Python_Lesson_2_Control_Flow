# x=5
# y=10
# name1="Alice"
# name2="Bob"

# #Numerical Comparisons
# print(f"{x} == {y} is {x == y}") #False - equals
# print(f"{x} != {y} is {x != y}") #True - not equal
# print(f"{x} < {y} is {x < y}") #True - less than
# print(f"{x} > {y} is {x > y}") #False - greater than
# print(f"{x} <= {y} is {x <= y}") #True - less than or equal 
# print(f"{x} >= {y} is {x >= y}") #False - greater than or equal

# #String Comparisons
# print(f"'{name1}' == '{name2}' is {name1 == name2}") #False 
# print(f"'{name1}' < '{name2}' is {name1 < name2}") #True (alphabetical) single quotes not needed here

# age=25
# voting_age=18

# print("Can this person vote?")
# print(f"Age: {age}, Voting Age: {voting_age}")
# print(f"Can vote: {age >= voting_age}")

# age1 = 18

# #Basic if statement
# if age1 >= 18:
#     print("You can vote!")
#     print("That's great!")
# else:
#     print("Will this print?")

# print("This always prints")

age2 = 25

# #Multiple independent checks
# if age2 < 13: #independent if statements - prints all
#     print("Child Ticket: $5")
# if age2 >= 13 and age2 < 65: #both conditions must be met to be true or it will be false
#     print("Adult Ticket: $12")
# if age2 >= 65:
#     print("Senior Ticket: $8")
# if age2 >= 18:
#     print("You can vote")

#Only prints when one is true
if age2 < 13: 
    print("Child Ticket: $5")
elif age2 >= 13 and age2 < 65: 
    print("Adult Ticket: $12")
    if age2 >= 18:
        print("You can vote")
elif age2 >= 65:
    print("Senior Ticket: $8")
