
# import qrcode 
# text=input("Enter the text to convert in the QR code: ")

# filename=input("Enter the file name to save qrcode: " )

# def generate_qrcode(text,filename):
#     #qrcode make()
#     image_qrcode=qrcode.make(text)

#     #save the image
#     image_qrcode.save(filename)

# generate_qrcode(text,filename)  

import qrcode 

def generate_qrcode(filepath):
    with open(filepath, "r") as file:
        lines = file.readlines()

    text = lines[0].strip()
    filename = lines[1].strip()

    # QR code generate
    image_qrcode = qrcode.make(text)

    # QR code save
    image_qrcode.save(filename)

generate_qrcode('input.txt')



