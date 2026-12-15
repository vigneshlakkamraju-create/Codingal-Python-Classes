def second_largest(numbers):
    unique_sorted = sorted(set(numbers), reverse=True)
    if len(unique_sorted) < 2:
        return None, "Not enough unique numbers to determine the second largest."
    return unique_sorted[1], None

nums = [12, 45, 67, 23, 89, 45, 12]
result, error = second_largest(nums)

if error:
    print(error)
else:
    print(f"The second largest number is: {result}")