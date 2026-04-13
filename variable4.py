# x = "awesome"

# def myfunc():
#     print("Python is " + x)

# myfunc()

#......................................
x = "awesome" # global variable

def myfunc():
    x = "fantastic" # local variable has more power than global inside block
    print("Python is " + x)

myfunc()

print("Python is " + x)


#we can use global keyword to access the element

def myfunc():
    global x
    x = "fantastic"

myfunc()

print("Python is " + x)