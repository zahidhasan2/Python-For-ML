def is_even(n):
    return n % 2 == 0

numbers = [1, 2, 3, 4, 5, 6]


evens = list(filter(is_even, numbers))
print(evens)  # Output: [2, 4, 6]


num=[2,3,4,5]

print(list(filter(lambda x:x%2==0,num)))

