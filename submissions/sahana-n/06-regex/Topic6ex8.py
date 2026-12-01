import re

SAMPLE_TEXT = """Error: disk full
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
Meeting at 9:30, break 10:15:45, lunch 12:00, bad time 25:99"""

def error_lines(text):
    return re.findall(r"^error.*$", text, flags=re.IGNORECASE | re.MULTILINE)

def blocks(text):
    pattern = re.compile(
        r"^BEGIN\s+(?P<name>\w+)\s*\n(.*?)\nEND\s+(?P=name)\s*$",
        flags=re.IGNORECASE | re.MULTILINE | re.DOTALL,
    )
    results = []
    for match in pattern.finditer(text):
        name = match.group("name")
        body_lines = match.group(2).splitlines()
        results.append((name, body_lines))
    return results

def find_times(text):
    pattern = re.compile(
        r"""
        \b                      # start on a word boundary
        (?:[01]?\d|2[0-3])      # hours: 0-19 (optional leading 0 or 1) or 20-23
        :                       # separator
        [0-5]\d                 # minutes: 00-59
        (?::[0-5]\d)?           # optional seconds (:00 to :59)
        \b                      # end on a word boundary
        """,
        flags=re.VERBOSE,
    )
    return pattern.findall(text)

# --- Output ---
print(f"error lines: {error_lines(SAMPLE_TEXT)}")

for name, lines in blocks(SAMPLE_TEXT):
    print(f"block {name}: {lines}")

print(f"times: {find_times(SAMPLE_TEXT)}")

case_sensitive_errors = re.findall(r"^error.*$", SAMPLE_TEXT, flags=re.MULTILINE)
print(f"case-sensitive 'error' lines: {case_sensitive_errors}")
