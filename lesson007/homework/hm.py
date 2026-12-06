#2) კომენტარების სახით ჩამთვალეთ ყველა შედარებითი ოპერატორები და გააკეთეთ 5-5 ნაგალითი თითოეულზე.
# < : 10<5 20<10 50<20
# > : 5>2 2>1 20>10
# == : 10==10 20==20 40==40
# != : 5!=10 10!=20
# <= : 10<=10 20<=20
# >= : 50>=50 5>=5 
#3) კომენტარების სახით ახსენით რა არის logical operators, ჩამოწერეთ თითოეული და განმარტეთ რომელი რა დროს რა შედეგს გვიბრუნებს.
#logical operators არის სულ 3 გვარი not and or 
#not აბრუნებს საპირისპიროს 
#and აბრუნებს trueს თუ ორივე  პირობაა სწორი
#or აბრუნებს trueს თუ ერთი პირობაა მაინც სწორი
#4) გააკეთეთ 3-3 მაგალითი logical operator-ებზე.
print (True and  False)
print (False  and False)
print (True and True)

print (True or False)
print (False or False)
print (True or True)

print (not True or True)
print (False or not False)
print (not True or not True)
#5) მომხმარებელს შემოატანინეთ რიცხვი, შეინახეთ იგი ცვლადში და შეადარეთ იგი მეტია თუ არა თქვენს მიერ წინასწარ გამზადებულ რიცხვზე.
number=int(input("enter any number"))
print(number>10)
#6) მომხმარებელს შემოატანინეთ სახელი, შეინახეთ იგი ცვლადში და მკაცრად შეამოწმეთ უდრის თუ არა იგი თქვენს სახელს.
name=input("enter your name")
print(name =="oto")
#7) მომხმარებელს შემოატანინეთ თავისი ასაკი, შეინახეთ იგი ცვლადში და შეამოწმეთ მეტია თუ არა იგი 18.
number=int(input("enter your age"))
print(number>18)

