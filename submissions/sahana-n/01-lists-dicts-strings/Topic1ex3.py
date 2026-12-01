def mask_card(num):
    return "*"*(len(num)-4)+num[-4:]
 
def reverse_words(sentence):
    words=sentence.split()
    return " ".join(words[::-1])
 
def middle(text):
    mid = len(text) // 2
    if len(text) % 2 == 0:
        return text[mid - 1:mid + 1]
    return text[mid]
 
def every_other(text):
    return text[::2]
 