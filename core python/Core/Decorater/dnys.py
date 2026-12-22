# #3.
# def hi():
#     print('Hi')

# def hello(a):
#     print('Outer function')
#     a()

# hello(hi)

# #4 we can return
# def outarfun():
#     print("outar function")
#     def iner():
#         print("iner function")
#         return iner
#     res=outarfun()
#     res()

# #5 closure
# def fun1(a):
#   print("first function :",a)
#   def fun2():
#     print("second function : ",a)
#   return fun2
# res=fun1(40000)
# res()



# decoratar  -> Wrapper

def decoratar(a):
    print(" i am decorater")

    def wrapper(*ar):
        print("Time started")
        print("Befor calling")
        a(*ar)   
        print("time stoed")
        print("after calling")


@decoratar
def auth(a):
    print("Authantication is done")
# auth()

@decoratar
def sub(a,b):
    print(f"sub{a-b}")
    sub(10,5)
