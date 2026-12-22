n = int(input("Enter a number (try 5 or 12): "))
guess = input("Guess its binary representation: ")

input("Binary, Press Enter")
print(" decimal: ", n, " binary: ", bin(n)[2:], " your guess: ", guess)

input("AND both bits must be 1, Press Enter")
print(" 12=", bin(12)[2:])
print(" 10 =", bin(10)[2:])
print("  AND =", bin(12 & 10)[2:])

input("OR either bit must be 1, Press Enter")
print(" 12 | 10 =", bin(12 | 10)[2:])