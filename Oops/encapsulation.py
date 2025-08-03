class Bank:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance
    def get_balance(self):
        d={"dinga":"1234","dingi":"3456"}
        u_name=input("Enter the user name:").lower()
        if u_name in d:
            pin=input("Enter the pin:")
            if pin in d[u_name]:
                print(self.__balance)
            else:
                print("Invalid pin")
        else:
            print("Inavalid user name")
    def set_balabnce(self):
        d={"dinga":"1234","dingi":"3456"}
        u_name=input("Enter the user name:").lower()
        if u_name in d:
            pin=input("Enter the pin:")
            if pin in d[u_name]:
                amt=int(input("Enter the amount:"))
                self.__balance+=amt
            else:
                print("Invalid pin")
        else:
            print("Inavalid user name")
dinga=Bank("dinga",1000)
dingi=Bank("dingi",500)
dinga.get_balance()
print("For deposite")
dinga.set_balabnce()
print("After deposite")
dinga.get_balance()      
print("*"*10)
dingi.get_balance()
print("For deposite")
dingi.set_balabnce()
print("After deposite")
dingi.get_balance()  
