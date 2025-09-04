def squared(n):
    squared_numbers = []
    for i in range(1, n+1):
        squared_numbers.append(i * i)
    return squared_numbers

print(squared(10))


def squaredNumbers(n):
    num = 0
    for i in range(1, n+1):
        num += i ** 2
    return num


print(squaredNumbers(10))


def recursiveSquared(n):
    if n == 1:  # Base case
        return 1
    else:   # Recursive step
        return n ** 2 + recursiveSquared(n - 1)


print(recursiveSquared(10))