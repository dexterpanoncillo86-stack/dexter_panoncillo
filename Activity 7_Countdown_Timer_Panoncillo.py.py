
print("=== Multiplication Table ===")
num = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

print("\n")

print("=== Password Retry ===")
correct_password = "1234"  
while True:
    password = input("Enter password: ")
    if password == correct_password:
        print("Access Granted!")
        break
    else:
        print("Wrong password, try again.")

print("\n")

print("=== Countdown Timer ===")
start = int(input("Enter a number to start countdown: "))
for i in range(start, -1, -1):
    print(i)