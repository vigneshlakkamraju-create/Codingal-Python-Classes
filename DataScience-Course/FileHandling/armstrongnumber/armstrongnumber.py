def read_whole_number(prompt):
    while True:
        text = input(prompt).strip()
        if text == "":
            return None
        if text.isdigit():
            return int(text)
        print("Please enter a whole number.")

def is_armstrong(n):
    power = len(str(n))
    total = 0
    steps = 0
    temp = n

    while temp > 0:
        digit = temp % 10
        total += digit ** power
        temp //= 10
        steps = steps + 1

    return total == n, steps

test_numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 153, 370, 371, 407, 9474]
for num in test_numbers:
    result, steps = is_armstrong(num)
    if result:
        print(num,"is an Armstrong number digit steps =", steps)
    else:
        print(num,"is not an Armstrong number digit steps =", steps)
print()

while True:
    number = read_whole_number("Enter a whole number to check for Armstrong (or blank to quit): ")

    if number is None:
        print("No number got printed. Program finished")
        break
    result, steps = is_armstrong(number)
    print()
    print(number,"is an Armstrong number:", result)
    print("digit steps =", steps)
    print()