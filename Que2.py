Num = int(input("Enter your number: "))

count = 0

while Num > 0:
    count = count + 1
    Num //= 10

print("The number of digits in the given number is:", count)