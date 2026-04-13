
#system

# request, Response Cycle

# Ostad ar platform a account create kora >>> POST
# Course details dekhar request kori >>>>>>>> GET
# Ami nijer profile update korte pari>>>>>>>> PUT/PATCH
# Ostad ar kono course delete korte para >>>> DELETE 

import requests
#GET REQUEST
# response=requests.get("https://jsonplaceholder.typicode.com/posts")
# print(response.status_code)
# print(response.json())

#POST REQUEST
# data={'userId': 1, 'id': 1, 'title': 'for test'}
# response=requests.post("https://jsonplaceholder.typicode.com/posts",json=data)
# print(response.status_code)
# print(response.json())

# update request
# data={'userId': 1, 'id': 1, 'title': 'for test(updated)'}
# response=requests.put("https://jsonplaceholder.typicode.com/posts/1",json=data)
# print(response.status_code)
# print(response.json())

# detele 

response=requests.delete("https://jsonplaceholder.typicode.com/posts/1")
print(response.status_code)
print(response.json())
