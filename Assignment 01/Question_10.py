# Q10

#  . Take a decimal number as input (like  45.78 ) and output its:
#  • 
# integer part - 
# 45
#  • 
# fractional part - 
# .78

num = float(input())

integer_part = int(num)
fractional_part = num - integer_part

print(integer_part)
print(f"{fractional_part:.2f}")



print(integer_part)
print(str(fractional_part)[1:4])   # removes leading 0


