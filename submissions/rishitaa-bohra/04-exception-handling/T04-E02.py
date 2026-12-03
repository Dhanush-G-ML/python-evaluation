path =r"C:\Users\Rishitaa.Bohra\Downloads\Python Training -Interns\Python Training -Interns\04-exception-handling\data\readings.txt"

def parse_readings(lines):
    values=[]
    bad=[]
    for num, line in enumerate(lines,start=1):
        text=line.strip()
        try:
            value=float(text)
        except ValueError:
            bad.append((num,text))
        else:
            values.append(value)
    return values,bad

with open(path,"r", encoding="utf-8") as file:
    lines = file.readlines()

values, bad = parse_readings(lines)
print("Lines:", len(lines))
print("Valid:", len(values))

invalid_lines = [number for number, text in bad]
print("Invalid lines:", invalid_lines)

for number, text in bad:
    print(f"  line {number}: {text!r}")


average = sum(values) / len(values)

print(f"Average: {average:.2f}")
print(f"Min: {min(values)}  Max: {max(values)}")