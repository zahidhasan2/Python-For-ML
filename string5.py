
def isPalindrome(s):
    s=s.lower()
    
    clean_strig=""
    
    for char in s:
        clean_strig=char+clean_strig
        
    if s==clean_strig:
        print("palindrome number")  
    else:
        print("isNotpalindrome")      
    


isPalindrome("madam")