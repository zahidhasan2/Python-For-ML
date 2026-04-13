n=int(input())

first=0
second=1
count=0
# 0 1 1 2 3 5
while (count<n):
    if(count<=1):
        fibo=count
    else:
        fibo=first+second
        first=second
        second=fibo    
    print(fibo,end="")
    count+=1
    
    