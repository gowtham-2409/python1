# user_password={"dinga":1234,"dingi":5678}
# user_pin={"dinga":1111,"dingi":2222}
# user_amt={"dinga":1000,"dingi":2000}

# print(f"\t\t\tBANKING APPLICATION")
# print(f"\t\t\t{"-"*19}\n")
# print(f"\t\t\tWELCOMW TO ABC BANK")
# print(f"\t\t\t{"-"*19}\n")
# print(f"\t1.LOGIN \n\n \t2.SIGNUP\n")
# o=input("Enter the option:").lower()

# if o=="login":
#     print(f"\t\tLOGIN")
#     print(f"\t{"-"*5}\n")

#     u_n=input("Enter the username:").lower()

#     if u_n in user_password:
#         pas=int(input("Enter the password:"))

#         if pas == user_password[u_n]:
#             print(f"\t 1.Deposite \n\t 2.withdraw \n\t 3.Balance check")
#             op=input("Enter the username:").lower()

#             if op == "deposite":
#                 amt=int(input("Enter the amount:"))
#                 pin=int(input("Enter the amount:"))

#                 if pin == user_pin[u_n]:
#                     print("Amount:",user_amt[u_n]+amt)
#                     print("Successfully deposite")

#                 else:
#                     print("Invalid pin")

#             elif op =="withdraw":
#                 pin=int(input("Enter the pin:"))

#                 if pin == user_pin[u_n]:
#                     amt=int(input("Enter the amount:"))

#                     if amt <= user_amt[u_n]:
#                         print("successfully withdraw")
#                         print("Balnace:",user_amt[u_n]-amt)

#                     else:
#                         print("Inbalance sufficent")

#                 else:
#                     print("Invalid pin")
            
#             elif op=="balance check":
#                 pin=int(input("Enter the pin:"))

#                 if pin == user_pin[u_n]:
#                     print("Balance:",user_amt[u_n])

#                 else:
#                     print("Invalid pin")

#             else:
#                 print("Inavalid option")     

#     else:
#         print("Invalid user")     

# elif o == "signup":
#     print(f"\t\tSIGNUP")
#     print(f"\t{"-"*6}\n")
#     c_u=input("Enter the user_name:").lower()
#     if c_u not in user_password[c_u]:
#         c_pas=int(input("Enter the password:"))
#         user_password[c_u]=c_pas
#         c_pin=int(input("Enter the pin:"))
#         user_password[c_u]=c_pin
#         amt=int(input("Enter the uamt:"))
#         user_password[c_u]=amt
#         print("create tha account successfully")

# else:
#     print("Invalid option")
        

            
