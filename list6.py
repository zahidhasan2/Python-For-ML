

mylist=["zahid","hasib","nadim","apple", "banana", "cherry"]

newlist=[]

# for x in mylist:
#     if "a" in x:
#         newlist.append(x)
#
# print(newlist)
# newlist = [expression for item in iterable if condition == True]
newlist=[x for x in mylist if "a" in x]

print(newlist)

