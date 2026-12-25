Num = int (input("Enter your numer: "))

for i in range(2, Num ):
    if Num % i == 0:
        print("Not a prime number")
        break

else:
    print("It is a prime number")