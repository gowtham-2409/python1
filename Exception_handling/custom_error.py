# class AgeError(Exception):
#     pass
# age=int(input("Enter the age:"))
# if age>=18:
#     print("Eligible")
# else:
#     raise AgeError("you are nor eligible")
############################
# class ZeroBalanceError(Exception):
#     pass
# class InsufficientBalanceError(Exception):
#     pass
# balance=100
# amt=int(input("Enetr the amount:"))
# if balance<0:
#     if amt<=balance:
#         print(f"withdraw of {amt} is successfully")
#     else:
#         raise InsufficientBalanceError(f"your are lack of {amt-balance} Rs")
# else:
#     raise ZeroBalanceError("you have zero balance in your account")
#############################
# b=10
# if b==0:
#     raise ZeroDivisionError("you cna not divide any number with zero")