# Q05. Write a function to return the sum of digit =s of a number n

def sumofDigits(n):
  sum = 0
  while n>0:
    sum += n%10
    n //= 10
  return sum

print(sumofDigits(317))