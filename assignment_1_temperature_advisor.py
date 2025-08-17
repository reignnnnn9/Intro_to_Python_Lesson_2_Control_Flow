temperature = int(input("What's the temperature in Celsius? "))

if temperature < 0:
    print("Wear a heavy coat!")
elif temperature <= 10:
    print("Wear a warm jacket!")
elif temperature <= 20:
    print("A light jacket is fine.")
else:
    print("T-shirt weather!")