#Grading system
score = int(input("Enter your test score: "))

if score >= 90:
    print("Grade A - Excellent")        #the order here matters code runs top to bottom
elif score >= 80:
    print("Grade B - Good Job!")
elif score >=70:
    print("Grade C - Satisfactory")
elif score >= 60:
    print("Grade D - Needs improvment")
else:
    print("Grade F - Please see the teacher")

print("End of grading")

#Traffic light system
light_color = input("What color is the traffic light?: ").lower()

print(light_color)

if light_color == "green":
    print("Go!")
elif light_color == "yellow":
    print("Caution - prepare to stop")
elif light_color == "red":
    print("Stop!")
else:
    print("Invalid color - check the light!")

#Logical operators

is_sunny = True
is_warm = True
has_time = False

# and: all conditions must be true for string to be true

if is_sunny and is_warm: #same as if is_sunny == True and is_warm == True: 
    print("Perfect beach day!")
if is_sunny and is_warm and has_time:
    print("Let's go to the beach!")
else:
    print("Maybe another time")

# or: at lease one condition must be true
is_raining = True
is_cold = True
is_tired = False

if is_raining or is_cold:
    print("Stay inside")

if is_raining or is_cold or is_tired:
    print("Good day to stay home")

# ==, !=
# not: flips true to false and false to true

is_weekend = False
is_busy = True

if not is_weekend: #not condition is asking if it is false
    print("It's a weekday")
if not is_busy:
    print("Free to hangout")
else:
    print("Too busy right now")

#