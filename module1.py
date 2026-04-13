import random

# help(random)
#print(dir(random))

def gen_pin():
    return random.randint(1,100)

print(f"your 4 digits pin {gen_pin()}")