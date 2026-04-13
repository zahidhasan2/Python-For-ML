# x =10 # global variable

# def func():
#     y=20  # local variable
#     x=200
#     print(y)
#     print(x)

# func()
# print(x)

#LEGB
# 1.local
# 2.enclosing
# 3.global
# 4.built in function


n="global" # global

def outer():
    n="enclosing" # enclosing
    def inner():
        # global n
        n="local" #local
        print(n)
    inner()
    print(n)
outer()
print(n)