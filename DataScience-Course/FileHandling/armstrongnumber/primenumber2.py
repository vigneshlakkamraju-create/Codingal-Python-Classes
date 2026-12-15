import math

def is_prime(n):
    if n < 2:
        return False, 0

    checks = 0
    divisor = 2
    limit = math.isqrt(n)


    while divisor <= limit:
        checks += 1
        if n % divisor == 0:
            return False, checks
        divisor += 1
    return True, checks

def brute_force_checks(n):
    if n < 2:
        return 0

    checks = 0
    for divisor in range(2, n):
        checks += 1
        if n % divisor == 0:
            break

    return checks

def print_table(rows):
    header = f"{'Number':<10}{'Is Prime':<8}{'Brute Force Checks':<20}{'Optimized Checks':<20}"
    sep = '-' * len(header)
    print(header)
    print(sep)
    for num, prime_flag, w_checks, b_checks in rows:
        print(f"{num:<10}{str(prime_flag):<8}{b_checks:<20}{w_checks:<20}")


test_numbers = [2, 4, 7, 110, 13, 162, 119, 22, 2512312312, 29123123]
table_rows = []

for number in test_numbers:
    prime_flag, w_checks = is_prime(number)
    b_checks = brute_force_checks(number)
    table_rows.append((number, prime_flag, w_checks, b_checks))

print_table(table_rows)

try:
    user_number = int(input("Enter a number to check if it's prime: "))
    prime_flag, w_checks = is_prime(user_number)
    b_checks = brute_force_checks(user_number)
    status = "is prime" if prime_flag else "is not prime"
    print(f"{user_number} is {status}.")
    print(f"While loop checks: {w_checks}")
    print(f"Brute force checks: {b_checks}")
except ValueError:
    print("Error: Please enter a valid integer.")
