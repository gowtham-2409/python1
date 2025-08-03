#1.wap print number of time hello world
# n=int(input("Enter the values:"))
# while n<=5:
#     print("Helle World")
#     n+=1
#######################
#2.wap to print 1 to 10 
# n=int(input("Enter the values:"))
# while n<=10:
#      print(n,end=" ")
#      n+=1
######################
#3.wap to print 10 to 1 
# n=int(input("Enter the values:"))
# while n>=1:
#      print(n,end=" ")
#      n-=1    
#####################
#4.wap to print even number 1 to 10 
# n=int(input("Enter the values:"))
# while n<=10:
#      if n%2==0:
#         print(n,end=" ")
#      n+=1 
#####################
#5.wap to print odd number 1 to 10 
# n=int(input("Enter the values:"))
# while n<=10:
#      if n%2!=0:
#         print(n,end=" ")
#      n+=1 
#####################
#6.wap to print factorial number 
# n=int(input("Enter the values:"))
# fact=1
# while n>0:
#     fact=fact*n
#     n-=1
# print(fact)
#####################
#7.wap to reverse the given number
# n=int(input("Enter the values:"))
# re=0
# while n>0:
#     rem=n%10
#     re=re*10+rem
#     n=n//10
# print(re)
#####################
#8.wap to palindrome the given number
# n=int(input("Enter the values:"))
# t=n
# re=0
# while t>0:
#     rem=t%10
#     re=re*10+rem
#     t=t//10
# if n==re:
#     print("Palindrome")
# else:
#     print("Not Palindrome")
#####################
#9.wap to sum of all digits present in the given number
# n=int(input("Enter the values:"))
# s=0
# while n>0:
#     rem=n%10
#     s=s+rem
#     n=n//10
# print(s)
#####################
#10.wap to find ths number of digits present in  the given number
# n=int(input("Enter the values:"))
# c=0
# while n>0:
#     c+=1
#     n=n//10
# print(c)
#####################
#11.wap the given number is amstrong number or not
# n=int(input("Enter the values:"))
# t,r=n,n
# s=0
# c=0
# while t>0:
#     c+=1
#     t=t//10
# while r>0:
#     rem=r%10
#     s=s+(rem**c)
#     r=r//10
# if n==s:
#     print("Amstrong number")
# else:
#     print("Not a Amstrong number")
#####################
#12.Fibonaci series
# n=int(input("Enter the values:"))
# a=0
# b=1
# print(a,b,end=" ")
# i=1
# while i<n-2:
#     c=a+b
#     print(c,end=" ")
#     a=b
#     b=c
#     i+=1
#####################
#13.Fibonaci series even nuber
# n=int(input("Enter the values:"))
# a=0
# b=1
# i=1
# while i<n-2:
#     c=a+b
#     if c%2==0:
#         print(c,end=" ")
#     a=b
#     b=c
#     i+=1
#13.Fibonaci series odd nuber
# n=int(input("Enter the values:"))
# a=0
# b=1
# i=1
# while i<n-2:
#     c=a+b
#     if c%2!=0:
#         print(c,end=" ")
#     a=b
#     b=c
#     i+=1
#####################
#14.perfect number
# n=int(input("Enter the values:"))
# i=1
# s=0
# while i<n: #i<n//2
#     if n%i==0:
#         s+=i
#     i+=1
# if n==s:
#     print("Perfect number")
# else:
#     print("Not a Perfect Number")
#####################
#15.perfect square
# n=int(input("Enter the values:"))
# t=n**0.5 # root of n is root value is 1/2 is 0.5
# if t==int(t):
#     print("Perfect Square")
# else:
#     print("Not a Perfect Square")
######################
# 16.Strong number
# n=int(input("Enter the values:"))
# t=n
# s=0
# while t>0:
#     rem=t%10
#     f=1
#     while rem>=1:
#         f=f*rem
#         rem-=1
#     s+=f
#     t=t//10
# if n==s:
#     print("strong number")
# else:
#     print("Not a Strong number")
#########################
#17.xylem and pholen number
# n=int(input("Enter the number:"))
# t=n
# o_s=0
# i_s=0
# while n>0:
#     rem =n%10
#     if n==t or n<10:
#         o_s+=rem
#     else:
#         i_s+=rem
#     n=n//10
# if i_s==o_s:
#     print("Xylem number")
# else:
#     print("Pholen number")
#########################
# lis=[]
# n=int(input("Enter a range:"))
# for i in range(0,n):
#     ele=int(input())
#     lis.append(ele)
# print("Original List",lis)
# print("***************************")
# freq={} 
# for item in  lis:
#     ifitem in freq:
#         freq[item]+=1
#     else:
#         freq[item]=1
# for key,value in freq.items():
#     print("%d:%d"%(key,value))
############################
#18.happy number
# n=int(input("Enter the values:"))
# while n>9:
#     sum=0
#     while n>0:
#         rem=n%10
#         sum+=rem**2
#         n=n//10
#     n=sum
# if n==1:
#     print("Happy number")
# else:
#     print("Not Happy number")
############################
#19.harshad number
# n=int(input("Enter the values:"))
# sum=0
# temp=n
# while n>0:
#     rem=n%10
#     sum+=rem
#     n=n//10
# if temp%sum==0:
#     print("Harshad number")
# else:
#     print("Not Harshad number")
############################
# 20.prime number
# n=int(input("Enter the value:"))
# for i in range(2,n):
#     if n%i==0:
#         print("Not a prime")
#         break
# else:
#     print("Prime number")