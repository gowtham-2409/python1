#positional arguments
# def demo(a,b,c,d):
#     print(a,b,c,d)
# demo(1,4,2,6)
########################
#key arguments
# def demo(a,b,c,d):
#     print(a,b,c,d)
# demo(a=1,b=4,c=2,d=6)
#######################
#positional & key arguments
# def demo (a,b,c,d,e,f,g,h):
#     print(a,b,c,d,e,f,g,h)
# demo(3,4,7,2,e=4,f=5,g=9,h=7)
#########################
#only positional arguments
# def demo(a,b,c,d,/):
#     print(a,b,c,d)
# demo(1,4,2,6)
# demo(1,2,c=3,d=5)        #error
############################
#only key arguments
# def demo(*,a,b,c,d):
#     print(a,b,c,d)
# demo(a=1,b=4,c=2,d=6)
# demo(1,2,c=3,d=5)     # error
############################
#only positional & only key arguments
# def demo (a,b,c,d,/,*,e,f,g,h):
#     print(a,b,c,d,e,f,g,h)
# demo(3,4,7,2,e=4,f=5,g=9,h=7)
# demo(2,3,4,d=5,e=6,f=9,g=4,h=9)
#############################
#variable positionl arguments
# def demo(*args):
#     print(*args)
#     print(args)
# demo(2,3,4,5,6,2)

# def add(*args):
#     sum=0
#     for i in args:
#         sum+=i
#     print(sum)
# add(1,2,3,4,5,6,7)
#############################
#variable key arguments
# def demo(**kwargs):
#     print(**kwargs)  #error
#     print(*kwargs)    #key value print
#     print(kwargs)      #dictionary
# demo(a=3,b=4,c=9,d=4,e=3,f=8)

# def mul(**kwargs):
#     m=1
#     for i in kwargs:
#         m*=kwargs[i]
#     print(m)
# mul(a=3,b=5,c=3,v=3)
############################
#both variable positional & variable key arguments
# def demo(*args,**kwargs):
#     print(args)
#     print(kwargs)
# demo(2,3,4,2,5,3,a=3,f=5,e=4,j=4)

# def add(*a,**k):
#     s=0
#     for i in  a:
#         s+=i
#     for j in k:
#         s+=k[j]
#     print(s)
#     print(sum(a)+sum(k.values()))
# add(2,3,5,6,a=5,g=8,e=5,j=9,o=7)
