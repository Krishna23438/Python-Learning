# Q07.Design a program to continuously input a number  n from user & print if it is positive or negative until the use enters "Quit"



while True:
    n = input("Enter a number (or type Quit to stop): ")

    if n.lower() == "quit":     # stop the loop
        break

    n = float(n)                # convert input to number

    if n > 0:
        print("Positive")
    elif n < 0:
        print("Negative")
    else:
        print("Zero")
