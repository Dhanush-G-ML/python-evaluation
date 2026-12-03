import re

def get_nested(data, path):
    current = data

    for key in path.split("."):
        if not isinstance(current, dict) or key not in current:
            return False, None
        current = current[key]

    return True, current

PLACEHOLDER_RE = re.compile(r"\{\{\s*(.*?)\s*\}\}")


def find_placeholders(template):
    paths = []

    for expr in PLACEHOLDER_RE.findall(template):
        path = expr.split("|", 1)[0].strip()
        paths.append(path)

    return paths


def render(template, context):
    missing = []

    def replace(match):
        expr = match.group(1).strip()

        parts = [p.strip() for p in expr.split("|")]
        path = parts[0]

        found, value = get_nested(context, path)

        default_value = None
        has_default = False

        for filt in parts[1:]:
            if filt.startswith("default:"):
                has_default = True
                default_value = filt[len("default:"):]

        if not found:
            if has_default:
                value = default_value
            else:
                missing.append(path)
                return match.group(0)

        for filt in parts[1:]:
            if filt == "upper":
                value = str(value).upper()
            elif filt == "lower":
                value = str(value).lower()
            elif filt == "title":
                value = str(value).title()
            elif filt.startswith("default:"):
                pass

        return str(value)

    rendered = re.sub(PLACEHOLDER_RE, replace, template)
    return rendered, missing


template = (
    "Hello {{ user.name|title }}, you have {{ count }} new messages.\n"
    "Your plan: {{plan|upper}}. Coupon: {{ coupon|default:none }}. "
    "Account: {{ account.id }}."
)

context = {
    "user": {"name": "asha nair"},
    "count": 3,
    "plan": "pro"
}

print("Placeholders:", find_placeholders(template))

text, missing = render(template, context)

print(text)
print("Missing:", missing)