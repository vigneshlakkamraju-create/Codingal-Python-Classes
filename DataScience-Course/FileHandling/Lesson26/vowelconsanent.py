VOWELS = "aeiouAEIOU"

def count_letters(text):
    vowels = 0
    consonants = 0

    for char in text:
        if char.isalpha():
            if char in VOWELS:
                vowels += 1
            else:
                consonants += 1
    return vowels, consonants

user_text = input("Enter a string to count vowels and consonants: ").strip()
vowel_count, consonant_count = count_letters(user_text)


print(f"Vowels: {vowel_count}")
print(f"Consonants: {consonant_count}")
