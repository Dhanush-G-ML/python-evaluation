# T05-E01 - JSON basics: dumps and loads
#
# Using `json.dumps` and `json.loads` on the dictionary below:
#
# 1. Print the compact JSON text (`compact: ...`).
# 2. Print an indented version (2 spaces) with sorted keys.
# 3. Write `roundtrip(obj)` that converts an object to JSON text and back. Show how the type of `scores` changes, what `married` and `nickname` become, and whether the round trip gives an equal object.
# 4. Show what happens to integer dictionary keys: print `roundtrip({1: "a", 2: "b"})`.
# 5. Try to dump a dictionary containing a `set`, catch the `TypeError` and print its message.

import json

data = {
    "name": "Asha",
    "age": 30,
    "married": False,
    "scores": (90, 85),
    "nickname": None,
    "height": 1.68,
}

compact_json = json.dumps(data)
print(f"Compact: {compact_json}")

indented_json = json.dumps(data, indent=2, sort_keys= True)
print(f"Indented: {indented_json}")

def roundtrip(obj):
    json_text = json.dumps(obj)
    return json.loads(json_text)

result = roundtrip(data)

print(f"Scores type before: {type(data["scores"])} after: {type(result["scores"])}")
print(f"Married after: {result["married"]}")
print(f"Nickname after: {result["nickname"]}")

print(f"Equal after round trip: {data== result}")

print("Integer dictionary keys:")
print(roundtrip({1: "a", 2: "b"}))

try:
    json.dumps({"numbers": {1,2,3}})
except TypeError as e:
    print(e)