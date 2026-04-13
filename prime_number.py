

# def prime_number(num):
#     if num<=1:
#         return False
    
#     for i in range(2,num):
#         if num%i==0:
#             return False
#             break
#     return True

# prime=prime_number(8)

# if prime:
#     print("Prime number")

# else:
#     print("not a prime number")    

def is_prime(num):
    if num <=1:
        return False
    
    for i in range(2, num):
        if num % i == 0:
            return False
    
    return True


n = int(input("Enter limit: "))
count = 0

for i in range(1, n + 1):
    if is_prime(i):
        count += 1

print("Total prime numbers:", count)