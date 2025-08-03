# #type
# n=10
# m="hello"
# print(type(n))
# print(type(m))
#################
# #id
# print(id(n))
# print(id(m))
################
# #chr(number)
# print(chr(65))
# print(chr(97))
################
# #ord(character)
# print(ord("B"))
# print(ord("a"))
#################
# #div mod(v1,v1)
# print(divmod(4,2))
# print(divmod(13,2))
###################
#abs(symbol value)
# print(abs(-4))
# print(abs(-5))
#####################
#enumerate(coolection)
# l=["gowtham","hello","apple"]
# for i,j in enumerate(l):
#     print(i,j)
#1
# l=["apple","orange","mango","apple","orange","mango"]
# d={}
# for i ,j in enumerate(l):
#     if i%2==0:
#         k=j[:len(j)//2]
#         v=j[len(j)//2:][::-1]
#         d[k]=v
#     else:
#         k=j[:len(j)//2][::-1]
#         v=j[len(j)//2:]
#         d[k]=v
# print(d)
#2
# d={"fruit":["mango","apple","kivi"],"plant":["neem","money","rose"],
# "vegetable":["onion","tomato","potato"]}
# for i,j in enumerate(d,start=1):
#     print(f"{i}.{j}")
#     for k,l in enumerate(d[j]):
#         print(f"\t{chr(97+k)}.{l}")
#########################
#zip(iterable1,iterable2,....)
# l=[1,2,3,4,5]
# l2=[6,7,8,9,10]
# r=[]
# for i,j in zip(l,l2): #or for i in range(len(l)):
#     e=i*j                       #e=l[i]*l2[i]
#     r.append(e)
# print(r)
# 1.
# n=["dinga","dingi","manga","mangi"]
# s=[1000,2000,3000,4000]
# c=[100,200,300,400]
# d1={}
# d2={}
# for i,j,k in zip(n,s,c):
#     key=i
#     d1[key]=j
#     d2[key]=k
# print(d1)
# print(d2)
#2
# l=[1,2,3,4,5]
# l2=[6,7,8,9]
# for i,j in zip(l,l2): 
#     print(i,j)
#######################
#zip_longest
# from itertools import zip_longest
# l=[1,2,3,4,5]
# l2=[6,7,8,9]
# for i,j in zip_longest(l,l2): 
#     print(i,j)
#1
# n=["dinga","dingi","manga","mangi"]
# s=[1000,2000,3000]
# d={}
# for i,j in zip_longest(n,s,fillvalue=0):
#     v=j+j*10/100
#     d[i]=v
# print(d)
########################
#pandas
# import pandas as pd
# n=["dinga","dingi","manga","mangi"]
# s=[1000,2000,3000,4000]
# c=[100,200,300,400]
# dic={"NAME":"n","SALARY":"s","COMMISSION":"c"}
# d=pd.DataFrame(dic)
# print(d)
#############################
#Lambda function
#variable_name=lambda arg1,arg2..arg n:condition
#print(variable_name(arg1,arg2...arg n)
# add=lambda a,b:a+b
# print(add(3,5))
# l=lambda a:len(a)
# print(l("hello"))
# r=lambda a:a[::-1] if len(a)%2==0  else a.upper()
# n=input("Enter the string:")
# print(r(n))
#################################
#Map function
#map(function,itterable)
# l=[2,3,4,5,6,7,8]
# a=lambda a:a**3
# r=map(a,l)
# print(list(r))

# def cube(n):
#     return n**3
# l=[2,3,4,5,6,7,8,9]
# for i in l:
#     print(cube(i))

# a=lambda a:a**3
# l=[2,3,4,5,6,7,8]
# for i in l:
#     print(a(i))

# l=[1,2,3,4,5,6,8,9]
# def cube(n):
#     return n**3
# r=map(cube,l)
# print(list(r))
#####
l=[2,3,4,5,6,7,8]
l1=[9,8,7,6,5,4,4]
# def add(x,y):
#     return x+y
# for i,j in zip(l,l1):
#     print(add(i,j))

# def add (x):
#     return x[0]+x[1]
# r=map(add,zip(l,l1))
# print(list(r))

# a=lambda x,y:x+y
# for i,j in zip(l,l1):
#     print(a(i,j))

# a=lambda x:x[0]+x[1]
# r=map(a,zip(l,l1))
# print(list(r))
#####
# l=["  gowtham  ","  jaideep  ","  harish  ","  sehwac  "]
# def remone(s):
#     return s.strip()
# for i in l:
#     print(remone(i))

# a=lambda s:s.strip()
# r=map(a,l)
# print(list(r))
#####
# l=["apple","banana","orange","grapes"]
# def vowel(n):
#     if n[0] in "aeiouAEIOU":
#         return n
#     else:
#         return None
# for i in l:
#         print(vowel(i))

# re=[]
# a=lambda n:n if n[0].lower() in "aeiou" else None
# r=map(a,l)
# for i in r:
#     if i!=None:
#         re.append(i)
# print(re)
############################
#Filter function
#filter(function,itterable)
# lst=[1,2,3,4,5,6,7,8,9,10]
# a=lambda n:n%2==0
# r=filter(a,lst)
# print(list(r))

# l=[1,2,3,4,5,6,7,8,9,10]
# a=lambda n:n%2==0
# r=filter(a,l)
# k=lambda m:m**2
# s=map(k,r)
# print(list(s))
############################
#Gobal scope
# a=10
# print(f"I am printing outside function {a}")
# def demo():
#     global a
#     a=20
#     print(f"I am printing inside function {a}")
# demo()
# print(f"I am printing after function {a}")
##########################
# local scope
# def sample():
#     a=10
#     print(f"I am printing inside function {a}")
#     def demo():
#         nonlocal a
#         a=20
#         print(f"I am printing inside nested function {a}")
#     demo()
#     print(f"I am printing outside nested function {a}")
# sample()
#############################
# nonlocal scope
# a=10
# print(f"I am printing outside function {a}")
# def sample():
#     global a
#     a=100
#     print(f"I am printing inside function {a}")
#     b=78
#     print(f"I am printing inside function {b}")
#     def demo():
#         global a
#         a=20
#         print(f"I am printing inside nested function {a}")
#         nonlocal b
#         b=90
#         print(f"I am printing inside nested function {b}")
#         c=280
#         print(f"I am printing inside nested function {c}")
#     demo()
#     print(f"I am printing outside nested function {b}")
# sample()
# print(f"I am printing outside  function {a}")