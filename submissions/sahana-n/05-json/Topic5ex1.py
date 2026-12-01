import json
 
sample = {
    "name": "Asha",
    "age": 30,
    "married": False,
    "scores": (90, 85),
    "nickname": None,
    "height": 1.68,
}
 
# Compact JSON
print("compact:", json.dumps(sample))
 
# Indented JSON
print("indented:")
print(json.dumps(sample, indent=2, sort_keys=True))
 
 
def roundtrip(obj):
    text = json.dumps(obj)
    return json.loads(text)
 
 
new_obj = roundtrip(sample)
 
print("scores type before:", type(sample["scores"]).__name__,
      "| after:", type(new_obj["scores"]).__name__)
 
print("married after:", new_obj["married"],
      "| nickname after:", new_obj["nickname"])
 
print("equal after round trip:", sample == new_obj)
 
print("int keys:", roundtrip({1: "a", 2: "b"}))
 
try:
    json.dumps({"data": {1, 2, 3}})
except TypeError as e:
    print("TypeError:", e)