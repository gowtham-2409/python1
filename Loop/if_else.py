# n=int(input("Enter the values:"))
# if n==0:
#     print("The number is a zero")
# else:
#     print("The number is not a zero")

########################
# n1=int(input("Enter the values:"))
# n2=int(input("Enter the values:"))
# if n2!=0 and n1%n2==0:
#     print("divide")
# else:
#     print("not divide")
#######################
# n=input("enter the value:")
# if n.lower() in "aeiou" and len(n)==1:
#     print(f"{n} is a vowel")
# else:
#     print("not a vowel")
########################
# n=input("enter the value:")
# if n[0].lower() in "aeiou" :
#     print("starting letter is a vowel")
# else:
#     print("not a vowel")
##########################
# n=int(input("Enter the values:"))
# if n%5==0:
#     print("The number is multiple of 5")
# else:
#     print("The number is not multiple of 5 ")
#########################
# n=int(input("Enter the values:"))
# if n%2==0 and n%3==0:
#     print("The number is divisible by both 2 and 3")
# else:
#     print("The number is not divisible by both 2 and 3 ")
#######################
# n=input("enter the value:")
# if n[::-1]==n:
#     print("This is palindrome")
# else:
#     print("This is not palindrome")
#####################
# n=int(input("enter the value:"))
# m=str(n)
# if m[::-1]==str(n):
#     print("This is palindrome")
# else:
#     print("This is not palindrome")
#####################
# n=int(input("enter the value:"))
# if 1<=n<=100:
#     print(f'{n} is a range 1 to 100')
# else:
#     print("not a range")
########################
# n1=int(input("enter the side 1:"))
# n2=int(input("enter the side 2:"))
# n3=int(input("enter the side 3:"))
# if n1 == n2 == n3:
#     print("The triangle is equilateral.")
# else:
#     print("The triangle is not equilateral.")
##########################
#1.
# n=int(input('Enter the value:'))
# if n%2==0:
#     print("Square is",n**2)
# else:
#     print("cube is",n**3)
###########################
#2.
# n=int(input('Enter the age:'))
# if n >= 18:
#     print("You are eligible to vote")
# else:
#     print("You are not eligible to vote")
############################
#3.
# n=int(input('Enter the value:'))
# if n>0:
#     print("HI")
# else:
#     print("BYE")
#===========================
#4.
# n=input('Enter the value:')
# if n.islower():
#     print(n.upper())
# else:
#     print(n.lower())
#######################
#5.
# n=input('Enter the string:')
# m=ord(n[0])
# if m%2==0:
#     print("Even")
# else:
#     print("Odd")
#######################
#6.
# n=input('Enter the value:')
# if not n.isalnum():
#     print("Special character")
# else:
#     print(" Not Special character")
############################
#7.
# n=input('Enter the value:')
# a=len(n)//2
# if n[a].islower():
#     print(n[a].upper())
#     f_h=n[:len(n)//2]
#     s_h=n[len(n)//2+1:]
#     print(f_h+n[a].upper()+s_h)
# else:
#     print(n[0])
#########################
#if-elif-else:
# n=input('Enter the value:').lower()
# if n=="psp":
#     print("Pyspider")
# elif n=="qsp":
#     print("qspider")
# elif n=="jsp":
#     print("jspider")
# elif n=="prosp":
#     print("prospider")
# else:
#     print("Invalid batch code")
#######################
# Interest calculate

# amt=int(input("Enter the amount:"))
# print("Loan Type:")
# print(
#         "1. Agriculture Loan \n" \
#         "2. Car Loan \n" \
#         "3. House Loan \n" \
#         "4. Educational Loan \n"
#     )

# s = int(input("Select Loan Type from 1, 2, 3, 4 = "))
# print("       RECEIPT      ")
# print("-" * 20)
# print("Amount_taken:",amt)
# if s == 1:
#     i=(amt*5)//100
#     print("Interest_amount:",i)
#     print("Total_amount:",amt+i)
    
# elif s == 2:
#     i=(amt*10)//100
#     print("Interest_amount:",i)
#     print("Total_amount:",amt+i)
    
# elif s == 3:
#     i=(amt*15)//100
#     print("Interest_amount:",i)
#     print("Total_amount:",amt+i)
    
# elif s == 4:
#     i=(amt*17)//100
#     print("Interest_amount:",i)
#     print("Total_amount:",amt+i)
    
# else:
#     print("Select the invalid Loan type")

# print("-" * 20)
##############################
#nested if 
# n=int(input("Enter the value:"))
# if n==0:
    # print("neutral number")
# elif n>0:
    # if n%2==0:
        # print("Positive even number")
    # else:
        # print("Positive odd number")
# elif n<0:
    # if n%2==0:
        # print("negative even number")
    # else:
        # print("negative odd number")
#########################
# dic={'vadapalani':1,'arumbakam':2,'cmbt':3,'koyambedu':4,'anna nagar':5,'tirumangalam':6}
# start=input("Enter the Start station:").lower()
# if start in dic:
#     end=input("Enter the End station:").lower()
#     if end in dic:
#         print("Gender: \n 1.male \n 2.female")
#         fare=dic[end]-dic[start]  
#         #fare=abs(dic[end]-dic[start])            ##reverse the station
#         s=input("Enter the Gender male or female:").lower()
#         if s=="male":
#             print("Male: \n 1.adult \n 2.child")
#             o=input("Enter the adult or child:").lower()
#             if o=="adult":
#                 f=fare*5
#             elif o=='child':
#                 f=fare*5-fare*5*15//100
#             else:
#                 print("Invalid option")
#         elif s=="female":
#             f=0
#         else:
#             print("Invalid Gender")
#         print("\t\t\tWELCOME TO MTC")
#         print(f'\t\t{'-'*25}')
#         print(f"\t\tStart:{start}\n\t\tEnd:{end}\n\t\tFare:{f}.RS")
#         print("\t\t\t\tHappy journy")
#         print(f'\t\t{'-'*25}')
#     else:
#         print("Invalid End point")

# else:
#     print("Invalid Start point")


#output:

# Enter the Start station:vadapalani
# Enter the End station:anna nagar
# Gender:
#  1.male
#  2.female
# Enter the Gender male or female:male
# Male:
#  1.adult
#  2.child
# Enter the adult or child:child
#                         WELCOME TO MTC
#                 -------------------------
#                 Start:vadapalani
#                 End:anna nagar
#                 Fare:17.RS
#                                 Happy journy
#                 -------------------------
