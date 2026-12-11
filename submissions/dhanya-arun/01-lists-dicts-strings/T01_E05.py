# T01-E05 - Letter frequency with a dictionary
#
# Write `letter_frequency(text)` that counts each letter ignoring case and ignoring anything that is not a letter, returning a dictionary such as `{"t": 3, ...}`. Write `top_n(freq, n)` that returns the `n` most common letters as `(letter, count)` pairs, highest count first and alphabetical order when counts are equal. Print the number of distinct letters and the top 5 as `letter: count`.

def letter_frequency(text):
    freq = {}
    for char in text.lower():
        if char.isalpha(): 
            freq[char] = freq.get(char, 0) + 1
    return freq

def top_n(freq, n):
    return sorted(freq.items(), key=lambda item: (-item[1], item[0]) )[:n]

def main():
    text = "The quick brown fox jumps over the lazy dog and the cat"
    
    freq = letter_frequency(text)
    print(f"Number of distinct letters: {len(freq)}")
    print("Top 5 letters:")

    for letter, count in top_n(freq, 5):
        print(f"{letter}: {count}")

if __name__ == "__main__":
    main()