# 1
n = int(input())
for i in range(1, n + 1):
    print(i, i ** 2, i ** 3)

# 2
n = int(input())
for i in range(n, 0, -1):
    print(i)

# 3
n = int(input())
tub = True
if n < 2:
    tub = False
for i in range(2, int(n ** 0.5) + 1):
    if n % i == 0:
        tub = False
        break
if tub:
    print("Tub")
else:
    print("Tub emas")

# 4
n = int(input())
a = 0
b = 1
for i in range(n):
    print(a)
    a, b = b, a + b

# 5
n = int(input())
for i in range(1, n + 1):
    if i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
