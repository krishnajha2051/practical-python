"""math = float(input("enter a mark in math="))
social = float(input("enter a mark in social="))
eng = float(input("enter a mark in English="))
computer = float(input("enter a mark in computer="))
sci = float(input("enter a mark in science="))
nep = float(input("enter a mark in Nepali="))
opt = float(input("enter a mark in opt math="))
total = float(math+social+eng+computer+sci+nep+opt)
per = float(total/7)
if per > 90:
    grade = "A+"
elif per > 80:
    grade = "A"
elif per > 70:
    grade = "B+"
elif per > 60:
    grade = "B"
elif per > 50:
    grade = "C+"
else:
    grade = "plz try again"

print(f'Your total mark {total}')
print(f'Your percentage {per:.2f}%')
print(f'Your Grade is {grade}')"""


# password checker
"""password = str(input("Plz enter valid password"))
if password == "admin":
    print("you are succussfully login")
elif password == "":
    print("Plz use password")
else:
    print("sorry try again")"""
"""
age = float(input("enter your age: "))
citizen= str(input("Enter Your country: "))
if (age>= 18 and citizen=="nepali".upper()):
    print("yor are eligible for vate")
else:
    print("not voter")"""

name = str(input("Enter your Name: "))
Exp = float(input("Enter Your Experience: "))
salary = int(input("Enter Your Salary Amount:"))
if Exp > 4:
    bonus_percentage = 20
elif Exp >= 3:
    bonus_percentage = 15
elif Exp >= 2:
    bonus_percentage = 10
else:
    bonus_percentage = 5
    
    bonus_amt = (salary*bonus_percentage)/100
    print("your Emp name is",name)
    print("Your Experience is",Exp)
    print("your salary is",salary)
    print("Your Bonus percentage",bonus_percentage)
    print("your bonus is",bonus_amt)