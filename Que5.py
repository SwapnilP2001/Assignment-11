Num = int(input("Enter your number: "))

Copy = Num

Reverse = 0

while Num > 0:
    Reverse = Reverse * 10 + Num % 10
    Num //= 10

if Reverse == Copy:
    print("The given number is a palindrome")
else:
    print("The given number is not a palindrome")
