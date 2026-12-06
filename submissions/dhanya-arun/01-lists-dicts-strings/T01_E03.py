# T01-E03 - Slicing toolkit
#
# Write four small functions using only slicing and basic string operations:
#
# 1. `mask_card(number)` - replace all but the last four characters with `*`.
# 2. `reverse_words(sentence)` - reverse the order of the words.
# 3. `middle(text)` - the middle character of odd-length text, or the middle two characters of even-length text.
# 4. `every_other(text)` - characters at positions 0, 2, 4, ...
#
# Also print `"Programming"` reversed using a slice. Print the results in the order shown.

def mask_card(number):
    res= "*"*(len(number)-4) + number[-4:]
    return res

def reverse_words(sentence):
    words = sentence.split()
    op =  " ".join(words[::-1])
    return op

def middle(text):
    mid = len(text) // 2
    if len(text) % 2 == 0:
        return text[mid - 1:mid + 1]
    return text[mid]

def every_other(text):
    return text[::2]

sentence= "Hello my name is"
text = "sshfbf"
number = "4111111111111111111111"

print(mask_card(number))
print(reverse_words(sentence))
print(middle(text))
print(every_other(text))