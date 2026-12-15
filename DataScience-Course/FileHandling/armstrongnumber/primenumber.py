def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

numbers = [2, 4, 7, 10, 13, 16, 19, 22, 25, 29]
primes = [n for n in numbers if is_prime(n)]
print("Prime numbers:", primes)