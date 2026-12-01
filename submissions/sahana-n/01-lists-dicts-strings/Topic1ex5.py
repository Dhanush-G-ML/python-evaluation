def letter_frequency(text):
    freq={}

    for ch in text.lower():
        if ch.isalpha():
            freq[ch] = freq.get(ch,0) + 1

    return freq

def top_n(freq, n):
    return sorted(freq.items(), key=lambda x: (-x[1], x[0]))[:n]

text = "The quick brown fox jumps over the lazy dog and the cat"

freq=letter_frequency(text)

print(f"distinct letters: len(freq)")

for letter, count in top_n(freq, 5):
    print(f"{letter}: {count}")