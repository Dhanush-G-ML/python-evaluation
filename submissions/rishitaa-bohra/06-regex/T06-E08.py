import re

text = """Error: disk full
warning: low memory
ERROR: network down
info: all good
BEGIN config
port=8080
host=localhost
END config
begin Notes
free text
end notes
Meeting at 9:30, break 10:15:45, lunch 12:00, bad time 25:99
"""


def error_lines(text):
    pattern = r"^error.*$"
    return re.findall(pattern, text, re.IGNORECASE | re.MULTILINE)

def blocks(text):
    pattern = r"""
        BEGIN\s+(\w+)\s*\n    
        (.*?)                 
        \nEND\s+\1            
    """

    matches = re.findall(
        pattern,
        text,
        re.IGNORECASE | re.DOTALL | re.VERBOSE
    )

    result = []
    for name, content in matches:
        lines = content.strip().splitlines()
        result.append((name, lines))

    return result


def find_times(text):
    pattern = r"""
        \b
        (?:[01]?\d|2[0-3])    
        :
        [0-5]\d               
        (?:                   
            :
            [0-5]\d           
        )?
        \b
    """

    return re.findall(pattern, text, re.VERBOSE)


errors = error_lines(text)
print("error lines:", errors)

for name, lines in blocks(text):
    print(f"block {name}: {lines}")

print("times:", find_times(text))

case_sensitive = re.findall(
    r"^error.*$",
    text,
    re.MULTILINE
)
print("case-sensitive 'error' lines:", case_sensitive)