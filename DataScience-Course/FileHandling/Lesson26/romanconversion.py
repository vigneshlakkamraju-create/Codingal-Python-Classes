roman_map = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

def roman_to_int(text):
    if not text or any (ch not in roman_map for ch in text):
       return None, 0, "Invalid input: text must be a non-empty string containing only valid Roman numeral characters."

    total = 0
    steps = 0

    for i in range(len(text)):
        curr = roman_map[text[i]]
        steps += 1
        if i + 1 < len(text) and curr < roman_map[text[i + 1]]:
            total -= curr
        else:
            total += curr

    return total, steps, None

for test in ["III", "IV", "IX", "LVIII", "MCMXCIV", "XIV"]:
    value, steps, err = roman_to_int(test)
    if err:
        print(f"{test}: {err}")
    else:
        print(f"{test} = {value} (steps: {steps})")

user_roman = input("\n Enter a Roman numeral to convert: ").strip()
val, steps, err = roman_to_int(user_roman)
if err:
    print(err)
else:
    print(f"Integer: {val} (steps: {steps})")
    