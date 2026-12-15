def read_whole_number(prompt):
    while True:
        text = input(prompt)
        if text.isdigit() and int(text) <= 10000000000000:
            return int(text)
        print("Please enter a whole number from 0 to 1,000,000,000,000.")

def factors_brute(n):
    factors = []
    i = 1
    while i <= n:
        if n % i == 0:
            factors.append(i)
        i = i + 1
    return factors


def factors_pairs(n):
    factors = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            factors.append(i)
            if i != n // i:
                factors.append(n // i)
        i = i + 1
    factors.sort()
    return factors

n = read_whole_number("Enter a whole number: ")

if n <= 10000000000000: 
    print("Brute force :", factors_brute(n))
else:
    print("Brute force : number is too big, and would also take too long")

print("Factor pairs:", factors_pairs(n))