# color=input("enter your fav color:")
# print("your fav color is",color)


# number=int(input("ჩაწერეთ მთელი რიცხვი"))
# number=float(input("ჩაწერეთ ათწილადი რიცხვი"))
# print(number*number)

# birth=int(input("თქვენი დაბადების თარიღი"))
# print(2026-birth)


# number=input("შეიყვანეთ რიცხვი")

# print(type(number))
# number=int(number)
# print(type(number))

# car=input("enter your fav car")
# print("your fav car is",car)


# number1=int(input("enter another number"))
# number2=int(input("enter another number"))
# if number1  > number2:
#     print("highest")

#მომხმარებელს შემოაყვანინე username,password,age. თუ username არის "Adm1N" , password არის"Adm1N2000"  და Age"25"დაიპრინტოს username and password is correct. და თუ username და password არასწორია და age სწორია დაპრინტე No Access. 
#მომხმარებელს შემოაყვანინე weather და temp.თუ ამინდი არის მზიანი  და ტემპერატურა მეტია 25ის ან მეტის დაპრინტე "Good Weather For A Walk" ,  თუ წვიმიანი ან თოვლიანი ამინდია  და ტემპერატურა 5 ის ან 5ზე დაბალია დაპრინტე "Bad Weather For A Walk" 
username=input("enter your username")
password=input("enter your password")
age=int(input("enter your age"))

if username=="AdmiN" and password=="AdmiN2000"  and age=="25":
    print("your logged")
elif username!="AdmiN"  and password!="AdmiN2000" and age=="25":
    print("your not logged")

temp=int(input("enter any temp"))
weather=input("enter weather type")

if temp<="25" and weather=="sun":
    print("good weather for walk")
elif temp>="5" and weather=="snow":
    print("bad weather for walk")


#if ეს არის თუ
#else ეს არის სხვა შემთხვევაში

number=int(input("enter and number"))
if number % 2 == 0:
    print("even") 
if number % 2 != 0:
    print("odd")

temperature=int(input("enter any temp"))
if temperature>="25":
    print("its hot outside")
else:
    print("its not hot outside")