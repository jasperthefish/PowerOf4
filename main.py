# Write a Program to check if a number is the power of 4.

num  = int(input("Enter a non-zero positive integer: "))

while num <=0 :
    print("Enter a valid number.")
    num  = int(input("Enter a non-zero positive integer: "))

if (num & (num-1) == 0 )and ((num & 0x55555555) != 0):    # hexadecimal bitmask to move the number into odd position(?)
    print("The number is a power of four.")
else:
    print("The number is not a power of four.")