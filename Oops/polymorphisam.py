#Length function
# s="hello"
# l=[12,"hello",[12,4,5]] #set,tuple
# d={"k":63,"t":34}
# print(len(s)) #no.of character
# print(len(l)) #no.of element
# print(len(d)) #no.of key
#####################
#operater overloading
# print(2+3) #addition
# print("hel"+"lo") #concantination
# print([1,2,3]+[4,5,6]) #merging

# print(2*3) #multiplication
# print("hello"*10) #Relication
# print([1,2,3]*6) #Replication
##########################
#class and method
# class manager:
#     def credit_bill(self):
#         print("Phone_bill","Electricity_bill")
# class employee:
#     def credit_bill(self):
#         print("Laptop")
# m=manager()
# m.credit_bill()
# e=employee()
# e.credit_bill()
#############################
#Inheritance
# class Vehicle:
#     def __init__(self,name,speed):
#         self.Brand=name
#         self.Speed=speed
#     def type(self):
#         print("Types of vehical")
# class Car(Vehicle):
#     def type(self):
#         print("Move..")
# class Boat(Vehicle):
#     def type(self):
#         print("SAIL..")
# class Flight(Vehicle):
#     def type(self):
#         print("Fly..")
# def mediator(obj):
#     print(obj.Brand)
#     print(obj.Speed)
#     obj.type()
# c=Car("BMW",300)
# b=Boat("Reel Ambition",45)
# f=Flight("Air Asian",500)
# mediator(c)
# print("*"*10)
# mediator(b)
# print("*"*10)
# mediator(f)