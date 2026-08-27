# import random
# print (random.random())
# number=random.randint(0,40)
# print (number)
temparature= float (input("enter the current temparature "))
if 15<=temparature <=35:
    outfit= "t shirt"
    print ("its warm today")
    print ("wear a ",outfit)
else:
    print ("its cold today")
    print ("wear a jacket")

isRaining=input("is it raining today? ").lower()
if isRaining==("yes"):
    print ("bring an umbrella ")
else:
    print ("you dont need an umbrella")
car=input("do you have a car? ")
if car==("yes"):
    print ("you can drive")
else:
    print ("you cannot drive so you have to go to the bus stop")