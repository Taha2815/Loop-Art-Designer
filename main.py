print("===== STAR PATTERN =====")

r = int(input("Enter rows: "))

for i in range(1, r + 1):
    print("* " * i)


print("\n===== FLOYD'S TRIANGLE =====")

r = int(input("Enter rows: "))
n = 1

for i in range(1, r + 1):
    for j in range(i):
        print(n, end=" ")
        n += 1
    print()


print("\n===== DIAMOND PATTERN =====")

r = int(input("Enter odd number of rows: "))

for i in range(1, r + 1, 2):
    print(" " * ((r - i) // 2), end="")
    for j in range(1, i + 1):
        print(j, end="")
    print()

for i in range(r - 2, 0, -2):
    print(" " * ((r - i) // 2), end="")
    for j in range(1, i + 1):
        print(j, end="")
    print()