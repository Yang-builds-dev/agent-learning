i = 0
while i < 10:
    print(i)
    i += 1


def is_odd(n):
    return n % 2 == 1

for i in range(1, 11):
    if is_odd(i):
        print(f"{i} 是奇数")
    else:
        print(f"{i} 是偶数")