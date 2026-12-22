# def login():
#      print("Time started")
#      print("login is don")
#      print("time stopped")
# login()   

# def logout():
#      print("time started")
#      print("Logout is don")
#      print("time stopped")
# logout   

# def aut():
#      print("time started")
#      print("authentication")
#      print("time stopped")
# aut

# def add():
#      print("Time started")
#      print(" addtion = 30")
#      print("time stopped")

# add     



# #1. undarstand that your function is a object of function class
# a=10
# print(type(a))

# def demo():
#     print("i am in demo")
# print(type(demo)) 

# #2. we can stord the function in variable
# def demo():
#     print("i am in demo")
# x=demo()    
# print(type(demo))
# x()

# #3. we can pass the function as the argument to another function
# def hi():
#     print("i am from hi")
# def usit(a):
#     print(a)
#     a()
#     usit(hi)

# #4. ew can return a function from another function
# def outerfun():
#     print("i am in outer function")
#     def inerfun():
#         print("i am in iner function")
#     return inerfun
# res=outerfun()
# res()         

# #5. clousore
# def outefun(a):
#     print("i am in outer function",a)
#     def inerfun():
#         print("i am in iner function")
#     return inerfun
# res=outefun(10)
# res() 


def oterfun(a):
    print("i am in decoreatar")
    def innerfun(*ar):
        print("Time Started")
        a(*ar)
        print("Time Stopped")
    return innerfun

@oterfun
def login():
    print("Login is done")    
@oterfun
def loogut():
    print("Logout is done") 
def add(a,b):
    print(a+b)

# res=oterfun(login)
# res()
# res=oterfun(loogut)
# res()
login()
loogut()
add(12,3)