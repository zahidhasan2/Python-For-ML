

#set are unchangeable(add,remove),unordered,not allowing duplicates,unindexing.
thisset = {"apple", "banana", "cherry"}

# set constructor >> set()
print(thisset)

thisset.add("orange")
thisset.remove("orange")
# To remove an item in a set, use the remove(), or the discard() method.
#thisset.discard("banana")


print(thisset)