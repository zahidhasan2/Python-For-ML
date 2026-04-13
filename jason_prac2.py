import json

# some JSON:
x =  '{ "name":"John", "age":30, "city":"New York","is_log":true}'

#deserialization
y = json.loads(x)

print(y)