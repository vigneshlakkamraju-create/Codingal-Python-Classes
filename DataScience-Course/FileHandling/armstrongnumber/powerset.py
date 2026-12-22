def is_power_of_two(num):
    return num > 0 and (num & (num - 1)) == 0

try:
    num = int(input("Enter a number: ").strip())
    if is_power_of_two(num):
        print(f"{num} is a power of two.")
    else:
        print(f"{num} is not a power of two.")
except ValueError:
    print("Invalid input. Please enter a valid integer.")