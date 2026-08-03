# Program to check whether a given year is a leap year.

print("=== Leap Year Checker ===")

year = int(input("Enter a 4-digit year: "))

if len(str(year)) != 4:
    print("Please enter a valid 4-digit year.")
else:
    if year % 400 == 0:
        print("It's a leap year.")
    elif year % 100 == 0:
        print("It's not a leap year.")
    elif year % 4 == 0:
        print("It's a leap year.")
    else:
        print("It's not a leap year.")