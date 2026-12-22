# 02 - not - xor - shifts.py
# Topic: NOT, XOR, Left Shift, Right Shift

n = int(input("Enter a number (try 5 or 12): "))
guess = int(input("Left shift doubles it. Guess: " + str(n) + " << 1 = "))

input("NOT - flips bits, Press Enter")
print(" 12=", bin(12)[2:])
print(" NOT 12 =", ~12 & 0xFF)

input("XOR - either bit must be 1, Press Enter")
print(" 12 ^ 10 =", (12 ^ 10))

input("Left shift doubles it, Press Enter")
print("  ", n, "<< 1 =", n << 1, n << 1, "your guess: ", guess)

input("Right shift halves it, Press Enter")
print("  ", n, ">> 1 =", n >> 1, n >> 1, "your guess: ", guess)