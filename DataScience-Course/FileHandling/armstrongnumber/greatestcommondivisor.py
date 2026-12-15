def gcd_brute(first, second):
    if first == 0 and second == 0:
        return None, 0
    if first == 0:
        return second, 0
    if second == 0:
        return first, 1

    steps = 0
    for candidate in range(min(first, second), 0, -1):
        steps += 1
        if first % candidate == 0 and second % candidate == 0:
            return candidate, steps
    return 1, steps

def gcd_euclid(first, second):
    steps = 0
    a, b = first, second
    while b != 0:
        steps += 1
        a, b = b, a % b
    return a, steps

def compare(first, second):
    b_gcd, b_steps = gcd_brute(first, second)
    e_gcd, e_steps = gcd_euclid(first, second)
    print(f"Pair: ({first}, {second}):")
    print(f"  Brute Force GCD: {b_gcd}, Steps: {b_steps}")
    print(f"  Euclid's GCD: {e_gcd}, Steps: {e_steps}")

def par_pair(raw):
    parts = raw.split.split()
    if len(parts) != 2:
        return None, "Error: Input must "
        "contain exactly two numbers."
    try:
        a, b = int(parts[0]), int(parts[1])
    except ValueError:
        return None, "Error: Both inputs must be integers."
    if a < 0 or b < 0:
        return None, "Error: Both numbers must be non-negative."
    if a == 0 and b == 0:
        return None, "Error: At least one number must be non-zero."
    return (a, b), None

test_pairs = [(16,24), (48, 18), (56, 98), (101, 103), (0, 5), (572828, 6282892), (0, 0)]
for pair in test_pairs:
    compare(*pair)

user_input = input("Enter two non-negative integers separated by space: ")
if not user_input.strip():
    print("Demo only mode: No input provided.")
else:
    pair, err = par_pair(user_input)
    if err:
        print(err)
    else:
        print("\n Your Inuput")
        compare(*pair)