def swap_num(a,b):
    
    print(f"Before swaping: a={a} and b={b}")
    
    a=a+b
    b=a-b
    a=a-b
    print(f"After swaping: a={a} and b={b}")

swap_num(10,5)