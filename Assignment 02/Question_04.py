# Q04. Write a function to return the count the number of digits in a number n.

def numberofdigits(n):
    count = 0           # define inside function
    while n > 0:
        n //= 10
        count += 1
    return count        # return the count

print(numberofdigits(317))
