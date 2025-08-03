#general exception
# s="hello"
# try:
#     print(b)
# except:
#     print("error")
# else:
#     print("No error")
# finally:
#     print("i am always exceute")
######################
#specific exception
# s="hello"
# try:
#     print(s[100])
# except(IndexError) as mgs:
#     print(mgs)
# else:
#     print("No error")
# finally:
#     print("i am always exceute")
#######################
#generic exception
# s="hello"
# try:
#     print(s.append(o))
# except(IndexError,NameError,AttributeError) as mgs:
#     print(mgs)
# else:
#     print("No error")
# finally:
#     print("i am always exceute")
#######################
#Multiple exception
# s="hello"
# try:
#     print(s[100])
# except(IndexError) as mgs:
#     print(mgs)
# except(NameError) as mgs:
#     print(mgs)
# except(TypeError) as mgs:
#     print(mgs)
# except(AttributeError) as mgs:
#     print(mgs)
# else:
#     print("No error")
# finally:
#     print("i am always exceute")
#######################