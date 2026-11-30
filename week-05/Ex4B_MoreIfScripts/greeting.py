hour = int(input("Enter the amount of hours between 0-23:"))

if hour >= 23 or hour <= 4:
    print("What are you doing up so late??")
elif hour < 10:
    print("Good Morning!")
elif hour < 17:
    print("Good Day!")
else:
    print("Good Evening!")
