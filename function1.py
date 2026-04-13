

def my_function(name):
    print("I am inside the function")


my_function("zahid")

# the function will receive a tuple of arguments,
# it can access the items accordingly
def func(*name):
    print("hi this zoo",name[1])


func("zad","jshd")

# the function will receive a dictionary of arguments
def my_function(**kid):
    print("His last name is " + kid["lname"])

my_function(fname = "Tobias", lname = "Refsnes")


def my_function(country = "Norway"):
    print("I am from " + country)

my_function("Sweden")
my_function("India")
my_function()
my_function("Brazil")



# You can also send arguments with the key = value syntax.
# This way the order of the arguments does not matter.

def my_function(child3, child2, child1):
    print("The youngest child is " + child3)

my_function(child1 = "Emil", child2 = "Tobias", child3 = "Linus")