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

#o'brien in double quotes cause the name has an ' so it will be easier to read with " "