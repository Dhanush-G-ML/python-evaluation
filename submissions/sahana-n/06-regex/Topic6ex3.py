import re

def collapse_spaces(text):
    return re.sub(r"\s+", " ", text).strip()

def mask_numbers(text):
    def replacer(match):
        digits = match.group(0)
        return "*" * (len(digits) - 4) + digits[-4:]
    
    return re.sub(r"\d{6,}", replacer, text)

def camel_to_snake(name):
    def replacer(match):
        return "_" + match.group(0).lower()
    
    return re.sub(r"[A-Z]", replacer, name).lstrip("_")

def censor(text, words):
    if not words:
        return text
    escaped_words = [re.escape(w) for w in words]
    pattern = r"\b(?:" + "|".join(escaped_words) + r")\b"
    return re.sub(pattern, lambda m: "*" * len(m.group(0)), text, flags=re.IGNORECASE)

# --- Test Runs ---
print(repr(collapse_spaces(" too many \t spaces\n here ")))
print(mask_numbers("Call 9876543210 or card 4111111111111111, ref 12345"))

for word in ["userFirstName", "HTTPResponse", "simple"]:
    print(f"{word} -> {camel_to_snake(word)}")

print(censor("That was a Bad idea, a really BAD one, not badminton.", ["bad", "idea"]))
