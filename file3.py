import os
# os.remove("apple.txt")


if os.path.exists("demofile.txt"):
    print("file exits")
    
else:
    print("The file does not exist")


if os.path.exists("myfolder"):
    if not os.listdir("myfolder"):
        os.rmdir("myfolder")
    else:
        print("some file is exists")
        
else:
    print("file is not exits")        
            

