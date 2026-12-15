def word_frequency(text):
    frequency = {}
    for word in text.lower().split():
        clean_word = word.strip(".,!?;:\"'()[]{}")  
        if clean_word:
            frequency[clean_word] = frequency.get(clean_word, 0) + 1
    return frequency

scentence = input("Enter a sentence to analyze word frequency: ").strip()
counts = word_frequency(scentence)

for word, count in counts.items():
    print(f"'{word}': {count}")