'''

def decorator_name(variable_name):
    def inner(parameters):
        stmt
        variable_name(parameters)
    retun inner
@decorator_name
def function_name(parameters):
    stmt
function_name(arguments)

'''



# def outer(func):
#     def inner(a,b):
#         print('hey dinga you got :',end=' ')
#         func(a,b)
#     return inner
# @outer
# def add(a,b):
#     print(a+b)
# add(4,5)
# @outer
# def sub(a,b):
#     print(a-b)
# sub(4,2)
'''
hey dinga you got : 9
hey dinga you got : 2
'''

'''
wadf to print a msg before printing the sum of all the number's
'''
# def deco(func):
#     def inner(*args,**kwargs):
#         print('the sum of args and kwargs is:',end=' ')
#         func(*args,**kwargs)
#     return inner
# @deco
# def add(*args,**kwargs):
#     sum=0
#     for i in args:
#         sum+=i
#     for j in kwargs.values():
#         sum+=j
#     print(sum)
# add(1,2,3,4,5,a=6,b=7,c=8,d=9,e=10)
'''
wadf to make progra
m to wait for 5 sec while 
checking the OTP which user entered
'''

# from time import sleep
# import random
# otp=random.randint(1000,9999)
# print(otp)
# user_name = input('enter the user_name')
# ot = int(input('enter the otp'))
# def deco(func):
#     def inner():
#         print('verifying...')
#         sleep(5)
#         func()
#     return inner
# @deco
# def login():
#     # dinga
#     if user_name=='dinga':
#         if otp==ot:
#             print('login sucesfull')
#         else:
#             print('not sucesfull')
#     else:
#         print('not sucesfull')
# login()





'''
wadf to swap the numerator and denominator if the denominator is zero
else print the results as it is 
'''
# def deco(func):
#     def inner(a,b):
#        if b==0:
#            func(b,a)   #b=0 a=4
#        else:
#            func(a,b)
#     return inner
# @deco
# def div(a,b):
#     print(a//b)
# div(4,2)


# from time import sleep
# def deco(func):
#     def inner():
#         print('hello..')
#         sleep(3)
#         func()
#     return inner
# @deco function_name=deco(function_name)
# def wish():
#     print('good morning')
# wish()
# @deco
# def bye():
#     print('bye..')
# bye()

'''
parameterized decorator
def decorator_name(parameters)
    def outer(variable_name):
        def inner(parameters):
            stmt
            variable_name(parameters)
        return inner
    return outer
@decorator_name(value) FUNCTION_NAME =DECORATOR_NAME(VALUE)(FUNCTION_NAME)
def function_name(parameters):
    stmt
function_name(arguments)
'''
# from  time import sleep
# def is_sleep(n):
#     def outer(func):
#         def inner(a,b):
#             print('hello')
#             sleep(n)
#             func(a,b)
#         return inner
#     return outer
# @is_sleep(5)
# def add(a,b):
#     print(a+b)
# add(2,5)
# @is_sleep(2)
# def sub(a,b):
#     print(a-b)
# sub(4,2)

'''
wadf to execute the program for n no of times based on the user input
'''
# def execute(no):
#     def outer(func):
#         def inner():
#             for i in range(no):
#                 func()
#         return inner
#     return outer
# no=int(input('enter the number:'))
# @execute(no)
# def wish():
#     print('hello')
# wish()
# no=int(input('enter the number:'))
# @execute(no)
# def bye():
#     print('bye..')
# bye()