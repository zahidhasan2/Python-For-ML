# def square(x):
#     return x*x

# itr=[1,2,3,4,5]
# num=list(map(square,itr))
# print(num)

#.........................................
li=[2,3,4,5]

print(list(map(lambda x:x*x,li)))


# .....................................

str_nums = ['1', '2', '3', '4']

# Each string convert into int 
int_nums = list(map(int, str_nums))
print(int_nums)  # Output: [1, 2, 3, 4]


a = [1, 2, 3]
b = [4, 5, 6]

# Two list এর corresponding element summation
result = list(map(lambda x, y: x + y, a, b))
print(result)  # Output: [5, 7, 9]

words = ['python', 'map', 'function']

# Each word of first letter will be capitalize
capitalized = list(map(str.capitalize, words))
print(capitalized)  # Output: ['Python', 'Map', 'Function']

