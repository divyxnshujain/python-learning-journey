# age = 20
# citizen = True

# if age >= 18:
#     if citizen:
#         print("Eligible to vote")
#     else:
#         print("Citizenship required")
# else:
#     print("Age must be 18 or above")




# num = int(input("Enter a number: "))

# if num > 0:
#     print("Positive number")

#     if num % 2 == 0:
#         print("Even number")
#     else:
#         print("Odd number")

# else:
#     print("Not a positive number")




# num = int(input("Enter a number: "))

# if num > 0:
#     if num <= 100:
#         print("Number is between 1 and 100")
#     else:
#         print("Number is greater than 100")
# else:
#     print("Number is zero or negative")





# username = "admin"
# password = "1234"

# if username == "admin":
#     if password == "1234":
#         print("Login successful")
#     else:
#         print("Wrong password")
# else:
#     print("Wrong username")




# balance = 5000
# amount = 2000

# if amount > 0:

#     if amount <= balance:
#         balance = balance - amount
#         print("Withdrawal successful")
#         print("Remaining balance:", balance)

#     else:
#         print("Insufficient balance")

# else:
#     print("Invalid amount")




marks = int(input("Enter your marks: "))
entrance_exam = input("Enter True or false: ")

if marks >= 60:
    print("Minimum marks achieved")

    if entrance_exam == "True":
        print("Admission approved")
    else:
        print("Entrance exam required")

else:
    print("Admission rejected")



menu = "pizza"
quantity = 2
money = 500

if menu == "pizza":

    price = 200 * quantity

    if quantity > 0:

        if money >= price:
            print("Order confirmed")
            print("Total:", price)
            print("Change:", money - price)

        else:
            print("Insufficient money")

    else:
        print("Invalid quantity")

else:
    print("Item not available")