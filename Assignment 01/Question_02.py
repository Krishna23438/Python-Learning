#  Q2
#  . Take two numbers as input from the user and print their sum, difference, product ans quotient

def sum(a,b):
  print("The sum of two number is :",a+b)

def diff(a,b):
  if(a>b):
    print("The difference of two number is:" ,a-b)
  else:
    print("The difference of two number is:" ,b-a)

def product(a,b):
  print("The product of two number is:", a*b)

def divide(a,b):
  print("The quotient is :",a/b)

sum(2,3)
diff(4,2)
product(2,3)
divide(6,3)