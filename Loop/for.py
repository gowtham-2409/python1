#1.print 1 to 10
# n=int(input("Enter the number:"))
# for i in range(1,n+1):
#     print(i,end=" ")
##############################
#2.print 10 to 1
# n=int(input("Enter the number:"))
# for i in range(n,0,-1):
#     print(i,end=" ")
##############################
#3.traverse sting
# n=input("Enter the string:")
# for i in n:
#     print(i)
##############################
#4.traverse list
# n=list(input("Enter string: ").split())
# for i in n:
#     print(i)
##############################
#5.traverse dictionary
# n={"a":1,"b":2,"c":4,"d":6}
# for i in n:
#     print(i)
#     print(n[i])
# for i in n.items():
#     print(i)
##############################
# 6.new  list to exists list
# n=list(input("Enter string: ").split())
# no=[]
# for i in n:
#     no.append(i)
# print(n)
##############################
#7.even index string to list
# n=input("Enter string: ")
# l=[]
# for i in range(len(n)):
#     if i%2==0:
#         l.append(n[i])
# print(l)
##############################
#8.string to dictionry
# n=input("Enter string: ")
# d={}
# for i in n:
#     if i.isupper():
#         d[i]=i.lower()
#     else:
#         d[i]=i.upper()
# print(d)
##############################
#9. reverse list to dictionry 
# n=list(input("Enter string: ").split())
# d={}
# for i in n:
#     d[i]=i[::-1]
# print(d)
##############################
#10.homogenes or not
# n=list(map(int,input("Enter string: ").split()))
# a=True
# for i in n:
#     if type(n[0])==type(i):
#         pass
#     else:
#         a=False
#         break
# if a==True:
#     print("Hemo")
# else:
#     print("Hete")
#########################
#11.seperte the lst to dictionary
# l=["rose flower","neem plant","jasmine flower","apple fruits","tulasi plant","orange fruits"]
# d={}
# for i in l:
#     v,k=i.split()
#     if k in d:
#         d[k]=v
#     else:
#         d[k]=d[k]+[v]
# print(d)
