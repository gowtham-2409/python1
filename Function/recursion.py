#calling function itself
#avoid loop statement
# def fact(n):
#     if n==1:
#         return 1
#     else:
#         return n*fact(n-1)
# a=int(input("Enter the number:"))
# print(fact(a))
##########################
# def sum(n):
#     if n==0:
#         return 0
#     else:
#         return n%10+sum(n//10)
# a=int(input("Enter the number:"))
# print(sum(a))
#########################
# wap to reversed the string
# class Solution(object):
#     def addTwoNumbers(self, l1, l2):
#         s=0
#         r=0
#         for i in l1:
#             s=s*10+i
#         for j in l1:
#             r=r*10+j
#         a=0
#         while s>0:
#             l=s%10
#             a+=l
#             s=s//10
#         b=0
#         while r>0:
#             p=r%10
#             b+=l
#             r=r//10
#         return a+b
# l1=[2,4,3]
# l2=[5,6,4]
# o=Solution()
# print(o.addTwoNumbers(l1,l2))        
# class Solution(object):
#     def addTwoNumbers(self, l1, l2):
#         s=0
#         r=0
#         for i in l1[::-1]:
#             s=s*10+i
#         for j in l2[::-1]:
#             r=r*10+j
#         return s+r
# l1=[2,4,3]
# l2=[5,6,4]
# o=Solution()
# print(o.addTwoNumbers(l1,l2))


class Solution:
    def areOccurrencesEqual(self,s): 
        d = {}
        for i in s: 
            if i in d:
                d[i] += 1
            else:
                d[i] = 1
        all_vals = d.values()
        print(d)
        return len(set(all_vals)) == 1
        
s="abacbc"
o=Solution()
print(o.areOccurrencesEqual(s))
