

# exceptions vs errors

# error -->> compile time er errors
#             -->syntax error,
#             indentation error

#exceptions -->> runtime errors
#                indexing keys, value



try:
    with open("apple.txt","r") as f:
        print(f.read())
    print(10/10)
    x=int("12")
    x=[1,2,3,4]
    print(x[3])
    x=10
except ZeroDivisionError:
    print("zero is not possible to divide")
except FileNotFoundError:
    print("the file is not found")
except ValueError:
    print("value error")
except IndexError:
    print("invalid error")
except Exception as e:
    print("some error occurs",e)

else:
    print("some errors are occured")

finally:
    print("ata print hobe")

# custom or manual  error
def check_file(filename):
    if not filename.endswith('.txt'):
        raise ValueError("only .txt file allowed")
    print("valid file")

# custome exception
try:
    check_file("data.csv")
except Exception as e:
    print("value error",e)