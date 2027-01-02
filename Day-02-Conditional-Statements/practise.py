char = "a"

if char in "aeiou":
    print("Vowel")

else:
    print("Consonant")



is_raining = False

if not is_raining:
    print("Go outside")

else:
    print("Stay at home")



day = "Sunday"

if day == "Saturday" or day == "Sunday":
    print("Weekend")

else:
    print("Working day")




age = 22
has_license = True

if age >= 18 and has_license:
    print("You can drive")

else:
    print("You cannot drive")





units = 250

if units <= 100:
    bill = units * 3

elif units <= 200:
    bill = 100 * 3 + (units - 100) * 5

else:
    bill = 100 * 3 + 100 * 5 + (units - 200) * 8

print("Electricity bill:", bill)




age = int(input("Enter your age: "))
license = input("True or False:")

if age >= 18:

    if license == "True":
        print("You can drive")
    else:
        print("Get a driving license")

else:
    print("You are underage")





year = 2024

if year % 4 == 0:

    if year % 100 == 0:

        if year % 400 == 0:
            print("Leap year")
        else:
            print("Not a leap year")

    else:
        print("Leap year")

else:
    print("Not a leap year")




age = 25
salary = 50000
credit_score = 750

if age >= 21:

    if salary >= 25000:

        if credit_score >= 700:
            print("Loan approved")

        else:
            print("Low credit score")

    else:
        print("Salary too low")

else:
    print("Age requirement not met")