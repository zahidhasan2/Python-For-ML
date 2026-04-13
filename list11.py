numbers = [1, 2, 5, 6, 8]  

start=min(numbers)
end=max(numbers)

result=[]
for i in range(start,end+1):
    if i not in numbers:
        result.append(i)
        
print(result)        
        
        
        