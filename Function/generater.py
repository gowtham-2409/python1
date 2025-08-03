# l=[1,2,3,4,5,6,7,8,9,10]
# def even(n):
#     for i in l:
#         if i%2==0:
#             yield i
# print(list[even(l)])
# print(list(even(l)))
# ##########################
# l=[1,2,3,4,5,6,7,8,9,10]
# def odd(n):
#     for i in l:
#         if i%2!=0:
#             yield i
# print(list[odd(l)])
# print(list(odd(l)))
# ##########################
# def prime(n):
#     for i in range(1,n+1):
#         for j in range(2,i):
#             if i%j==0:
#                 break
#         else:
#             yield i
# a=int(input("Enter the number:")) 
# print(list(prime(a)))
################################
# l=['Apple','orange','mango','Gowtham','Jaideep','gowtham']
# def upper(a):
#     for i in l:
#         if i[0].isupper():
#             yield i
# print(list(upper(l)))
#################################
def maths(a):
    yield a**2
    yield a**3
n=int(input("Enter the numbe:"))
print(list(maths(n)))