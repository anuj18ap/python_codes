n = int(input("Enter number: "))
temp = n
total = 0

while n > 0:
    digit = n % 10
    total = total + digit ** 3
    n = n // 10

if temp == total:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")

