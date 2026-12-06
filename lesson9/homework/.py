#2 ნომერი
password = input("შეიყვანეთ პაროლი: ")

if password == "goa123":
    print("Password is correct!")
else:
    print("Incorrect password!")

number = int(input("შეიყვანეთ რიცხვი: "))

if number > 0:
    print("ეს რიცხვი დადებითი რიცხვია")
elif number < 0:
    print("ეს რიცხვი უარყოფითი რიცხვია")
else:
    print("ეს რიცხვი ნულია")
#3 ნომერი
age = int(input("შეიყვანეთ თქვენი ასაკი: "))

if age < 0:
    print("არასწორი ინფო")
elif age <= 12:
    print("ბავშვი ხარ")
elif age <= 19:
    print("მოზარდი/თინეიჯერი ხარ")
elif age <= 64:
    print("ზრდასრული ხართ")
elif age <= 120:
    print("ხანში შესული ხართ")
else:
    print("გურუ ან ჯადოქარი")
#4 ნომერი
num1 = int(input("შეიყვანეთ პირველი რიცხვი: "))
num2 = int(input("შეიყვანეთ მეორე რიცხვი: "))
num3 = int(input("შეიყვანეთ მესამე რიცხვი: "))

if num1 > num2 and num1 > num3:
    print(num1)
elif num2 > num1 and num2 > num3:
    print(num2)
else:
    print(num3)
#5 ნომერი
day = int(input("შეიყვანეთ რიცხვი 1-დან 7-მდე: "))

if day == 1:
    print("ორშაბათი")
elif day == 2:
    print("სამშაბათი")
elif day == 3:
    print("ოთხშაბათი")
elif day == 4:
    print("ხუთშაბათი")
elif day == 5:
    print("პარასკევი")
elif day == 6:
    print("შაბათი")
elif day == 7:
    print("კვირა")
else:
    print("არ ვიცი ეგ რა დღეა")
#6 ნომერი

number = int(input("შეიყვანეთ რიცხვი: "))

if number > 50:
    print(number * 5)
else:
    print(number ** 2)
#7 ნომერი
password = input("შეიყვანეთ პაროლი: ")

if password == "goa123":
    print("Password is correct!")
else:
    print("Incorrect password!")