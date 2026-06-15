# Q3.Write a function that prints the digits of a number ,n.
# for eg: n=317 ,there are 3 digits in it 3,1,2 & we need to print them

n = int(input())

def print_digits(n):
    for digit in str(n):
        print(digit)


# ✅ Method 2: Using while loop + modulo (without string)
def print_digits2(n):
    digits = []
    while n > 0:
        digits.append(n % 10)
        n //= 10

    # since digits are collected in reverse, print in correct order
    for d in reversed(digits):
        print(d)


# Method 3: If number may include negative sign
def print_digits3(n):
    for digit in str(abs(n)):   # abs removes minus sign
        print(digit)

print_digits2(n)



