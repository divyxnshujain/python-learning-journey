marks = int(input(" enter a number"))
if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
else:
    print("Grade C")






num = int(input(" enter a number"))

if num % 2 == 0:
    print("Even")
elif num % 2 != 0:
    print("Odd")
else:
    print("Invalid")





a = 10
b = 25
c = 15

if a > b and a > c:
    print("A is Largest")
elif b > a and b > c:
    print("B is Largest")
else:
    print("C is Largest")




light = "yellow"

if light == "red":
    print("Stop")
elif light == "yellow":
    print("Wait")
elif light == "green":
    print("Go")
else:
    print("Invalid Light")





num =  int(input(" enter a number"))

if num % 5 == 0 and num % 3 == 0:
    print("Divisible by both 3 and 5")
elif num % 3 == 0:
    print("Divisible by 3")
elif num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not Divisible")





username = input("Enter username: ")
password = input("Enter password: ")

if username == "daksh" and password == "12345":
    print("Login Successful")
elif username != "daksh":
    print("Invalid Username")
else:
    print("Invalid Password")





password = input("Enter password: ")

if len(password) >= 12:
    print("Strong Password")
elif len(password) >= 8:
    print("Medium Password")
elif len(password) >= 4:
    print("Weak Password")
else:
    print("Too Short")






a = int(input(" enter a number"))
b = int(input(" enter a number"))
operator = input(" enter a opreator")

if operator == "+":
    print(a + b)
elif operator == "-":
    print(a - b)
elif operator == "*":
    print(a * b)
elif operator == "/":
    print(a / b)
else:
    print("Invalid Operator")



balance = 5000
amount = int(input("Enter the amount to withdraw: "))

if amount <= 0:
    print("Invalid amount")
elif amount <= balance:
    print("Withdrawal successful")
else:
    print("Insufficient balance")




amount = int(input("Enter the amount: "))

if amount >= 5000:
    print("30% discount")
elif amount >= 3000:
    print("20% discount")
elif amount >= 1000:
    print("10% discount")
else:
    print("No discount")