# 1 soln:
age = int(input('Enter your age: '))
height = float(input('Enter your height in cm: '))
if age >= 12 and height >= 140:
    print('You are eligible to ride the roller coaster!')
else:
    print('Sorry, you do not meet the requirements to ride the roller coaster.')



# 2 soln:
color = input('Enter a color: ')
match color:
    case 'red':
        print('STOP')
    case 'yellow':
        print('SLOW')
    case 'green':
        print('GO')
    case _:
        print('Invalid color')



# 3 soln:
number = int(input('Enter a number: '))
match number:
    case 1:
        print('SPRING')
    case 2:
        print('SUMMER')
    case 3:
        print('AUTUMN')
    case 4:
        print('WINTER')
    case _:
        print('UNKNOWN')



# 4 soln:
username = input('Enter username: ')
password = input('Enter password: ')
if username == 'admin' and password == 'password123':
    print('valid login')
elif username == 'admin' and password != 'password13':
    print('wrong password')
elif username != 'admin' and password == 'password123':
    print('wrong username')
else:    print('invalid login')



# 5 soln:
age = int(input("Enter age: "))
income = int(input("Enter monthly income: "))
credit = int(input("Enter credit score: "))

if age >= 21 and age <= 60 and income >= 30000 and credit >= 700:
    print("Loan Approved")
else:
    # Priority: Credit > Income > Age
    if credit < 700:
        print("Loan Rejected: Low credit score")
    elif income < 30000:
        print("Loan Rejected: Low income")
    else:
        print("Loan Rejected: Age not in range")


# 6 soln:
age = int(input("Enter age: "))
member = input("Do you have a membership card? (yes/no): ")

if age < 12:
    print("Ticket is free")
else:
    if age <= 60:
        if member == "yes":
            print("Ticket price: Rs. 150")
        else:
            print("Ticket price: Rs. 200")
    else:
        print("Ticket price: Rs. 100")


# 7 soln:
salary = float(input("Enter salary: "))
years = int(input("Enter years of service: "))

if years > 5:
    bonus = salary * 0.05
    print("Bonus amount:", bonus)
else:
    print("No bonus")


# 8 soln:
radius = float(input("Enter radius: "))

area = 3.14 * radius * radius
print("Area of circle:", area)


# 9 soln:
age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ")
days = int(input("Enter number of days worked: "))
wage = 0

if age >= 18 and age < 30:
    if gender == 'M':
        wage = 700
    elif gender == 'F':
        wage = 750

elif age >= 30 and age <= 40:
    if gender == 'M':
        wage = 800
    elif gender == 'F':
        wage = 850

total = wage * days
print("Total wages =", total)



# 10 soln:
num = int(input("Enter a number: "))

if num % 3 == 0 and num % 5 == 0:
    print("Fizz Buzz")
elif num % 3 == 0 and num % 5 != 0:
    print("Fizz")
elif num % 5 == 0 and num % 3 != 0:
    print("Buzz")
else:
    print(num)