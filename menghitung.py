def sum_numbers(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

print(sum_numbers(5)) 


def factorial_even(n):
    if n % 2 != 0:
        return
    factorial = 1
    for i in range(2, n + 1, 2):
        factorial *= i
    return factorial

print(factorial_even(6))  

