Num = int(input("Enter your number: "))

Sum = 0

while Num > 0:
    Sum = Sum + Num % 10
    Num //= 10

print("The sum of the digits in the given number is:", Sum)