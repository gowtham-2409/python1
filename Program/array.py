# arr=[-2,3,4,-5,6,-3,8]
# a=sorted(arr)
# print(a)
# arr1=[1,2,0,0,1,2,0,1,2]
# a1=sorted(arr1)
# print(a1)
############################
# a=[1,2,3,4,5,6,7,8,10]
# n=len(a)+1
# for i in range(1,n+1):
#     if i in a:
#         pass
#     else:
#         print("Missing element:",i)
#############################
# a=[1,2,3,4,5,6]  #[2,1,4,3,6,5]
# i=0
# j=1
# a1=[]
# while i<j and j<len(a):
#     a1.append(a[j])
#     a1.append(a[i])
#     j+=2
#     i+=2
# print(a1)
###############################
# second longest number
# a=list(map(int,input().split()))
# f=sorted(a)
# print(f[len(a)-2])

# arr = [12, 35, 1, 10, 34, 1]

# # Initialize the largest and second largest to negative infinity
# largest = second_largest = float('-inf')

# # Loop through the array
# for num in arr:
#     if num > largest:
#         second_largest = largest
#         largest = num
#     elif num > second_largest and num != largest:
#         second_largest = num

# print(second_largest)

############################
# # reverse the array 
# def reverse(a):
# # print(a[::-1])
#     l=0
#     r=len(a)-1
#     while l<r:
#         a[l],a[r]=a[r],a[l]
#         l+=1
#         r-=1
#     return a
# a=[1,2,3,4,5,6,7,8,9,10]
# print(reverse(a))
##############################
# two sum
# class Solution(object):
#     def twosum(self,a,t):
#          for i in range(len(a)):
#               for j in range(i+1,len(a)):
#                    if a[i]+a[j]==t:
#                         return [i,j]
# a=[2,7,5,11,12]
# t=9
# o=Solution()
# print(o.twosum(a,t))
#########################
# class Solution:
#     def maxprofit(sel,prices):
#         min_price=float('inf')
#         max_profit=0

#         for i in prices:
#             min_price=min(min_price,i)
#             max_profit=max(max_profit,i-min_price)

#         return max_profit

# prices=[7,1,5,3,6,4]
# o=Solution()
# print(o.maxprofit(prices))
#################################
# max subarray

# class Solution:
#     def maxsubarray(sel,a):
#         ar=[]
#         ar.append(a[0])
#         max_ar=ar[0]
#         for i in range (1,len(a)):
#             ar.append(max(ar[i-1]+a[i],a[i]))

#             if ar[i] > max_ar:
#                 max_ar = ar[i]
#         return max_ar
# a=[-1,4,-2,1,2,4,-5,6]
# o=Solution()
# print(o.maxsubarray(a))   

###########################
# container with water

# class Solution:
#     def water(sel,a):
#         l=0
#         r=len(a)-1
#         max_w=0
#         while l < r:
#             cu=min(a[l],a[r]) * (r-l)
#             max_w = max(max_w,cu)

#             if a[l]<a[r]:
#                 l+=1
#             else:
#                 r-=1
#         return max_w

# a=[1,8,6,2,5,4,8,3,7]
# o=Solution()
# print(o.water(a))   

########################

# class Solution:
#     def rotate(self,a,k):
#         r=len(a)
#         t=a[r-k:]
#         for i in range(r-k-1,-1,-1):
#             a[i+k]=a[i]
#         for i in range(k):
#             a[i]=t[i]
#         return a
# a=[1,2,3,4,5,6,7]
# k=3
# o=Solution()
# print(o.rotate(a,k))

########################

# class Solution:
#     def matrics(self,a,k):
#         for i in a:
#             l=0
#             r=len(i)-1
#             while l<=r:
#                 mid=(l+r)//2

#                 if i[mid]==k:
#                     return True
#                 elif i[mid]>k:
#                     r=mid-1
#                 elif i[mid]<k:
#                     l=mid+1

#         return False
        
# a=[[1,3,5,7],[10,11,16,20],[23,30,34,60]]
# k=1
# o=Solution()
# print(o.matrics(a,k))

###############################




