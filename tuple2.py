
# convert tuple to list then convert into list to tuple 
mytuple = ("apple", "banana", "cherry","apple")

newlist=list(("apple", "banana", "cherry","apple"))
#print(newlist)

newlist[1]="kola"
mytuple=tuple((newlist))

print(mytuple)