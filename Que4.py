Num = int(input("Enter your number: "))

Reverse = 0

while Num > 0:
    Reverse = Reverse * 10 + Num % 10
    Num //= 10

print("The reverse of the given number is:", Reverse)