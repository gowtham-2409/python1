# def add(a,b):
#     print(a+b)
# add(1,8)
#####################
# def sub(a,b):
#     c=a-b
#     return c
# print(sub(5,2))
# ######################
# def even(n):
#     if n%2==0:
#         return True
#     else:
#         return False
# a=int(input("Enter the number:"))
# print(even(a))
# ############################
# def prime(n):
#     for i in range(2,n):
#         if n%i==0:
#             print("Not a prime")
#             break
#     else:
#         print("prime")
# a=int(input("Enter the element:"))
# prime(a)
############################
def prime(n):
    for i in range(2,n):
        if n%i==0:
            break
    else:
        print(n)
a=int(input("Enter the element:"))
for i in range(1,a+1):
    p=prime(i)
##############################



