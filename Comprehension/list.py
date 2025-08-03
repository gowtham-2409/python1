#only for loop
#[expression for variable_name in collection/range]
# l=[1,2,3,4,5,6]
# r=[i for i in l]
# print(r)
#####################
#Both for loop and if condition 
#[expression for variable_name in collection/range if condition]
#1.
# l=[1,2,3,4,5,6]
# r=[i for i in l if i%2!=0]
# print(r)
#####################
#For loop ,If and Else
#[expression if condition else expression for variable_name in collection/range ]
# l=[1,2,3,4,5,6,7,8,9,10]
# r=[i**2 if i%2==0 else i**3 for i in l]
# print(r)
#1.
# l=[114,430,7364,6470,1000]
# r=[i+100 if i%10==0 else i+50 for i in l]
# print(r)
#2.
# l=[1,2,3,4,5,6,7]
# r=[j**i for i,j in enumerate(l)]
# print(r)
#3.
# l=["dinga","orange","ramu","manga"]
# r=[i[::-1] if len(i)%2==0 else len(i) for i in l]
# print(r)