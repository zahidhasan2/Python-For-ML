
mylist=["zahid","apple", "banana", "cherry"]

#mylist.append("sharif")
mylist.insert(4,"afif")

#print((mylist))

list1=["hi","gi"]
list2=["apple","kola","jahid"]

list1.extend(list2)
print(list1)

# Add Any Iterable
# The extend() method does not have to append lists, you can add any iterable object (tuples, sets, dictionaries etc.)

thislist = ["apple", "banana", "cherry"]
thistuple = ("kiwi", "orange")
thislist.extend(thistuple)
print(thislist)