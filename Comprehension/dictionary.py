#only for loop
#{key:value for variable_name in collection/range}
# l=[1,2,3,4,5,6,7,8,9]
# d={i:j for i,j in enumerate(l)}
# print(d)
#############################
#Both for loop and if condition 
#{key:value for variable_name in collection/range if condition}
# l=["whatsapp","facebook","instagram","twitter"]
# d={i[:len(i)//2]:i[len(i)//2:] for i in l if len(i)%2==0}
# print(d)
############################
#For loop ,If and Else
#{key:value if condition else expression for variable_name in collection/range }
# l=["apple","instagram","mango","facebook","orange","whatsapp"]
# d={i:j[:len(j)//2][::-1] if j[-i] in "aeiouAEIOU" else j[len(j)//2:] for i,j in enumerate(l)}
# print(d)