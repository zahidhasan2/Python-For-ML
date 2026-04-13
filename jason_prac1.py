
import json

# a Python object (dict):
x = {
    "name": "John",
    "age": 30,
    "city": "New York",
    "is_log":True
}

#serialization
# convert into JSON:
y = json.dumps(x)

print(y)