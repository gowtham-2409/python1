# # class Solution(object):
# #     def lengthOfLastWord(self, s):
# #         a=s.split()
# #         b=len(a[-1])
# #         return b
# # s="Hello World"
# # o=Solution()
# # print(o.lengthOfLastWord(s))
# ########################
# # class Solution(object):
# #     def areequeal(self,s):
# #         d={}
# #         for i in s:
# #             if i in d:
# #                 d[i]+=1
# #             else:
# #                 d[i]=1
# #         return len(set(d.values()))==1
# # s='abacbc'
# # m=Solution()
# # print(m.areequeal(s))
# ############################
# # two sum
# # class Solution(object):
# #     def twosum(self,a,t):
# #          for i in range(len(a)):
# #               for j in range(i+1,len(a)):
# #                    if a[i]+a[j]==t:
# #                         return [i,j]
# # a=[2,7,5,11,12]
# # t=9
# # o=Solution()
# # print(o.twosum(a,t))
# ########################
# # class Solution(object):
# #     def getlucky(self,s,k):
# #         n=""
# #         for i in s:
# #             n+=str(ord(i)-ord("a")+1)
# #         m=int(n)
# #         j=0
# #         while j<k:
# #             s=0
# #             while m>0:
# #                 rem=m%10
# #                 s=s+rem
# #                 m=m//10
# #             m=s
# #             j+=1
# #         return s
# # s=input("Enter the sting:")
# # k=int(input("Enter the values:"))
# # o=Solution()
# # print(o.getlucky(s,k))
# #################
# # class Solution(object):
# #     def numOfStrings(self, patterns, word):
# #         c=0
# #         for i in patterns:
# #             if i in word:
# #                 c+=1
# #         return c
# # a = input().split()
# # b=input("Enter the string:")
# # o=Solution()
# # print(o.numOfStrings(a,b))
# #####################
# # class Solution(object):
# #     def isPalindrome(self, s):
# #         a=''
# #         for i in s:
# #             if i.isalnum():
# #                 a+=i
# #         l=0
# #         r=len(a)-1
# #         while l<r:
# #             if a[l]!=a[r]:
# #                 return False
# #             l+=1
# #             r-=1
# #         return True
# # s=("A man, a plan, a canal: Panama").lower()
# # o=Solution()
# # print(o.isPalindrome(s))
# ##########################
# # class Solution(object):
# #     def isAnagram(self, s, t):
# #         return sorted(s)==sorted(t)
# # s = "anagram"
# # t = "nagaram"
# # o=Solution()
# # print(o.isAnagram(s,t))
# ##########################
# # class Solution(object):
# #     def reverseString(self, s):
# #         a=s[::-1]
# #         return a
# # s=["h","e","l","l","o"]
# # o=Solution()
# # print(o.reverseString(s))
# ###########################
# # class Solution(object):
# #     def reverseString(self, s):
# #         l=0
# #         r=len(s)-1
# #         while l<r:
# #             s[l],s[r]=s[r],s[l]
# #             l+=1
# #             r-=1
# #         return s
# # s=["h","e","l","l","o"]
# # o=Solution()
# # print(o.reverseString(s))
# ##########################
# # n=15
# # a=[]
# # for i in range(1,n+1):
# #     if i%5==0 and i%3==0:
# #         a.append("FizzBuzz")
# #     elif i%3==0:
# #         a.append("Fizz")
# #     elif i%5==0:
# #         a.append("Buzz")
# #     else:
# #         a.append(str(i))
# # print(a)
# ##############################
# # class Solution(object):
# #     def duplicate(self, n):
# #         hashset=set()
# #         for i in n:
# #             if i in hashset:
# #                 return True
# #             hashset.add(i)
# #         return False   
# # n=list(map(int,input().split()))
# # o=Solution() 
# # print(o.duplicate(n))
# ##############################
# # class Solution(object):
# #     def duplicate(self, n):
# #         s=[]
# #         d=[]
# #         for i in n:
# #             if i not in d:
# #                 d.append(i)
            
# #             else:
# #                 s.append(i)
# #         return s
# # n=list(map(int,input().split()))
# # o=Solution() 
# # print(o.duplicate(n))

# ##############################
# class Solution(object):
#     def duplicate(self, n):
#         s=""
#         d=""
#         for i in n:
#             if i not in d:
#                 d+=i
            
#             else:
#                 s+=i
#         return len(s)
# n=input("enter:")
# o=Solution() 
# print(o.duplicate(n))


s = 'india is beautiful country'
dic = {}
s1=s.strip()
for i in s1:
    if i not in dic:
        dic[i]=1
    else:
        dic[i]+=1
print(dic)