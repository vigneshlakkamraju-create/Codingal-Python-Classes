def count_on_bits(num):
    count = 0
    while num > 0:
        if (num & 1) == 1:
            count += 1
        num >>= 1
    return count

input("Press Enter to start the program...")

try:
    num = int(input("Enter a positive integer: ").strip())
    if num <= 0:
        print("Error: Please enter a positive integer (> 0).")
    else:
        print(f"binary representation: {bin(num)}")
        print(f"Total ON (1) bits: {count_on_bits(num)}")
except ValueError:
    print("Error: Please make sure that you enter a valid integer")

    