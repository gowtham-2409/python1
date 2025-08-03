# class demo:
#     a=10
#     b=20
#     c=30
# o=demo()
# o2=demo()
# o.a=100
# print(demo.a)
# print(o.a)
# print(o2.a)
# o2.b=200
# print(demo.b)
# print(o.b)
# print(o2.b)
# demo.c=300
# print(demo.c)
# print(o.c)
# print(o2.c)
##########################
# class & object method
# class Bank:
#     b_name="SBI"
#     Ifsc="sbi000123"
#     def __init__(self,name,accno,mobileno):
#         self.name=name
#         self.accno=accno
#         self.mobile=mobileno
#     def display(self):
#         print(self.name,self.accno,self.mobile)
#     @classmethod
#     def dis(cls):
#         print(cls.b_name,cls.Ifsc)
#     def modify(self,newvalue):
#         self.accno=newvalue
# o=Bank("gowtham",123456789,87547436134)
# o1=Bank("jaideep",9876544321,8765754653)
# o.display()
# o1.display()
# o.modify(12345676543)
# Bank.dis()


