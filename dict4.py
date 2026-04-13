thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
#add value
thisdict["color"] = "red"
# update value
thisdict["year"]=2025
print(thisdict)
#another ways
thisdict.update({"year": 2020})
print(thisdict)

#remove item
thisdict.pop("model")
thisdict.popitem()
del thisdict["model"]
thisdict.clear()