# Q6 Write a program to  
# swap
#  values of two numbers entered by the user

temp = 0
def swap(a,b):
  temp = a
  a = b
  b = temp
  print(a,b)

swap(2,3)