# Arithmetic operators

# Operator	           Name	                             Example	
# +	                  Addition	                          x + y	
# -	                Subtraction	                          x - y	
# *	               Multiplication	                      x * y	
# /	                 Division	                          x / y	
# %	                 Modulus                              x % y	
# **	           Exponentiation	                      x ** y	
# //	           Floor division	                      x // y

x=10
y=3
print(x//y)

# Assignment operators
# Operator	                                      Example	
# =	                                              x = 5		
# +=	                                          x += 3		
# -=	                                          x -= 3		
# *=	                                          x *= 3		
# /=	                                          x /= 3		
# %=	                                          x %= 3	
# //=	                                          x //= 3		
# **=	                                          x &= 3	
# |=	                                          x **= 3		
# &=	                                          x |= 3	
# ^=	                                          x ^= 3	
# >>=	                                          x >>= 3	
# <<=	                                          x <<= 3		


# Comparison operators

# Operator	                      Name	         Example
# ==	                          Equal	          x == y	
# !=	                         Not equal	      x != y	
# >	                             Greater than	  x > y	
# <	                             Less than	      x < y	
# >=	               Greater than or equal to	  x >= y	
# <=	                Less than or equal to	  x <= y

# Logical operators

# Operator		             Example	
# and 		            x < 5 and  x < 10	
# or		            x < 5 or x < 4	
# not		            not(x < 5 and x < 10)


# Identity operators

# Operator	                        	Example
# is 		                            x is y	
# is not		                       x is not y

# Membership operators

# Operator	                  Example	
# in 		                  x in y	
# not in		              x not in y

# Bitwise operators

# Operator	Name	Example	
# &         AND		x & y	
# |	        OR		x | y	
# ^	        XOR		x ^ y	
# ~	        NOT		~x	
# <<	Zero fill left shift		x << 2	
# >>	Signed right shift		x >> 2


#operator precedence 

# PEMDAS
# P          Parenthesis
# E          Exponential
# M          Multiplication
# D          Division
# A          Addition
# S          Subtraction

x=(2+4) - 5 + 18/2 + 12*2 - 5**2
print(x)