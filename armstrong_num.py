def armstrong(num):
    temp = num
    sum = 0

    while temp > 0:
        digit = temp % 10
        sum += digit ** 3
        temp //= 10

    if sum == num:
        return True
    else:
        return False


number = int(input("Enter number: "))

if armstrong(number):
    print("Armstrong Number")
else:
    print("Not Armstrong Number")