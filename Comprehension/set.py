#only for loop
#{expression for variable_name in collection/range}
# l=[1,2,2,3,3,4,5,6,4,5,6,7,3,8,6,7,8]
# s={i**2 for i in l}
# print(s)
#########################
#Both for loop and if condition 
#{expression for variable_name in collection/range if condition}
# l=["amma","malayalam","orange","apple","mango","dad"]
# s={i for i in l if i[0]==i[-1]}
# print(s)
##############################
#For loop ,If and Else
#{expression if condition else expression for variable_name in collection/range }
# set={"Apple","orange","Mango","banana","Gowtham"}
# s={i if i[0].isupper() else i[::-1] for i in set}
# print(s)