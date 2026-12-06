# T01-E02 - Cleaning names with string methods
#
# Names typed by users are messy. Write `clean_name(raw)` that removes leading and trailing spaces, collapses repeated inner spaces to one space, and converts to title case. Write `initials(name)` that returns the initials separated by dots, for example `"Anna Maria Smith"` gives `"A.M.S."`. For each raw name print the cleaned name (with `repr`, so quotes are visible) and its initials.

def clean_name(raw):
    raw=raw.strip()
    raw=raw.title()
    return raw
 
def initials(name):
    names=name.split()
    initials=[]
    for n in names:
        initials.append(n[0])
    initials=".".join(initials)
    return initials
 
def final(names):
    for n in names:
        print(f"{clean_name(n)!r}","->",initials(clean_name(n)))
 
names = ["  aNNa   maRIA  smith ", "o'brien   john", "MARY-JANE watson", "li   wei"]
final(names)