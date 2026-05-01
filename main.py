a = int(input("Enter a number: "))

count = 0

for i in range(1, a + 1):
    if a % i == 0:
        count += 1

if count == 2:
    print("The number you entered is a prime number.")
else:
    print("It is a composite number.")

# for i in range(2, a + 1):
    # if a % i == 0 and a > 2:
        # print
    # elif a * i != a:
    #   print